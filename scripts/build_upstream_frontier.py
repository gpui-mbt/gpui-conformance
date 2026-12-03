"""Index source declarations in the pinned upstream GPUI crate, not inferred coverage."""
import argparse
from collections import Counter
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import subprocess
import tarfile
import tomllib

from build_test_catalog import ROOT, load_json

PIN = "990565e563c9973425dac6dd72606b0d2dd9e21f"
PREFIX = "crates/gpui/"
OUTPUT = ROOT / "frontier/upstream.json"


def classify(case):
    """Source-level routing hints; unknown capabilities are never exclusions."""
    path = PurePosixPath(case["path"]).relative_to(PREFIX)
    module = path.parts[1].split(".")[0] if len(path.parts) > 1 else path.stem
    elements = path.parts[1:] if path.parts[0] == "src" else ()
    category = None
    if module in {"geometry", "bounds_tree", "randomized_element_tree"}:
        category = "Layout and geometry"
    elif module in {"style", "taffy"}:
        category = "Layout and geometry"
    elif module == "elements" and elements and elements[0] == "elements":
        category = "Element lifecycle"
    elif module == "app":
        category = "Application and entity lifecycle"
    elif module in {"subscription", "arena"}:
        category = "Context, ownership, notifications, subscriptions"
    elif module in {"queue", "platform_scheduler", "executor"}:
        category = "Scheduling and timers"
    elif module in {"tab_stop", "keymap"}:
        category = "Focus and key bindings"
    elif module in {"input", "key_dispatch", "gestures", "interactive"}:
        category = "Input routing and propagation"
    elif module in {"text", "text_system"}:
        category = "Text measurement and editing"
    elif module == "scene":
        category = "Scene construction"
    elif module in {"color", "svg_renderer", "path_winding"}:
        category = "Rendering"
    elif module in {"window", "platform"}:
        category = "Window lifecycle"
    if module in {"geometry", "bounds_tree"}:
        domain = "geometry"
    elif module in {"key_dispatch", "keymap", "gestures", "input", "interactive", "tab_stop"}:
        domain = "input"
    elif module in {"color", "scene", "svg_renderer", "path_winding"}:
        domain = "painting"
    elif module in {"style", "taffy", "elements", "element", "randomized_element_tree"}:
        domain = "elements-layout"
    elif module == "text_system":
        domain = "text"
    elif module in {"platform", "window"}:
        domain = "platform-window"
    else:
        domain = module if path.parts[0] == "src" else path.parts[0]
    caps = []
    if case.get("attribute") in {"crate::test", "gpui::test", "gpui::property_test"}:
        caps.append("gpui-test-harness")
    if case.get("attribute") in {"proptest!::test", "gpui::property_test"}:
        caps.append("property-generator")
    example = case["kind"] == "example"
    pure = not example and path.as_posix() == "src/geometry.rs"
    if pure:
        caps.append("scalar-math")
    return dict(domain=domain, category=category,
                capabilities=caps or ["unassessed"],
                portability="portable" if pure else "unassessed",
                oracle="rust-assertions" if not example else "requires-observation",
                exclusion="example-not-test" if example else None, status="NOT_RUN")


def build(zed, revision):
    def git(*args):
        return subprocess.check_output(["git", "-C", zed, *args])

    revision = git("rev-parse", "--verify", revision + "^{commit}").decode().strip()
    listing = git("ls-tree", "-r", revision, "--", PREFIX).decode().splitlines()
    blobs = {path: header.split()[2] for line in listing for header, path in [line.split("\t", 1)]}
    # Archive only sources, not bundled fonts/resources. Reading Git objects ensures
    # local edits cannot silently alter source while retaining the same pin.
    paths = sorted(p for p in blobs if p.endswith(".rs") or p == PREFIX + "Cargo.toml")
    archive = git("archive", revision, "--", *paths)
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        source = {p: tar.extractfile(p).read() for p in paths}

    parser = ROOT / "scripts/frontier-parser/Cargo.toml"
    target = ROOT / "_build/frontier-parser"
    subprocess.run(["cargo", "build", "--quiet", "--locked", "--manifest-path", parser,
                    "--target-dir", target], check=True)
    cases = []
    for path in paths:
        if path.endswith(".rs"):
            parsed = subprocess.check_output([target / "debug/frontier-parser"], input=source[path])
            for row in parsed.decode().splitlines():
                line, name, attr = row.split("\t")
                cases.append(dict(id=f"test:{path}::{name}", kind="test", path=path,
                                  blob=blobs[path], name=name, line=int(line), attribute=attr))

    cargo = tomllib.loads(source[PREFIX + "Cargo.toml"].decode())
    examples = {}
    if cargo["package"].get("autoexamples", True):
        for path in paths:
            p = PurePosixPath(path).relative_to(PREFIX)
            if p.parts[0] != "examples" or p.suffix != ".rs":
                continue
            if len(p.parts) == 2:
                examples[p.stem] = str(p)
            elif len(p.parts) == 3 and p.name == "main.rs":
                examples[p.parent.name] = str(p)
    for ex in cargo.get("example", []):
        name = ex["name"]
        examples[name] = ex.get("path") or examples[name]
    manifest = load_json("web/examples.json")
    historical = {row["source"]: row["id"] for row in manifest["examples"]}
    for name, rel in examples.items():
        path = PREFIX + rel
        case = dict(id=f"example:{name}", kind="example", path=path, blob=blobs[path], name=name, line=1)
        if path in historical:
            case["historical_catalog_id"] = historical[path]
        cases.append(case)
    duplicate = [k for k, count in Counter(row["id"] for row in cases).items() if count != 1]
    if duplicate:
        raise ValueError(f"ambiguous case IDs: {duplicate}")
    for case in cases:
        case.update(classify(case))
    return dict(schema_version=1, upstream=dict(repository="zed-industries/zed", revision=revision),
                historical_catalog=dict(path="web/examples.json", upstream=manifest["upstream"]["revision"],
                                        sha256=hashlib.sha256((ROOT / "web/examples.json").read_bytes()).hexdigest()),
                counts=dict(sorted(Counter(row["kind"] for row in cases).items())),
                cases=sorted(cases, key=lambda r: r["id"]))


def guard_inventory(data, base_ref, repo=ROOT):
    """Never shrink an existing frontier via regenerated files on a branch."""
    def git(*args):
        return subprocess.check_output(["git", "-C", repo, *args]).decode().strip()

    base = git("merge-base", "HEAD", base_ref)
    path = "frontier/upstream.json"
    if not git("ls-tree", base, "--", path):
        return  # First introduction on this branch. Invalid refs have already failed.
    before = json.loads(git("show", f"{base}:{path}"))
    current = {r["id"]: r for r in data["cases"]}
    for old in before["cases"]:
        case = current.get(old["id"])
        if not case or case["kind"] != old["kind"] or (not old["exclusion"] and case["exclusion"]):
            raise ValueError(f"removed, retyped or newly excluded case since {base}: {old['id']}")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--zed", type=Path, default=ROOT.parent / "zed")
    cli.add_argument("--revision", default=PIN)
    cli.add_argument("--output", type=Path, default=OUTPUT)
    cli.add_argument("--base-ref", default="origin/main", help="conformance ref used for merge-base denominator guard")
    cli.add_argument("--check", action="store_true")
    args = cli.parse_args()
    data = build(args.zed, args.revision)
    guard_inventory(data, args.base_ref)
    encoded = (json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode()
    if args.check:
        if args.output.read_bytes() != encoded:
            raise SystemExit(f"stale inventory: {args.output}")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_bytes(encoded)
    print(data["upstream"]["revision"], data["counts"])
