# Upstream declarations

From the conformance root, run `python3 scripts/build_upstream_frontier.py --zed ../zed` to regenerate `frontier/upstream.json`. Run again with `--check` for a byte comparison. Python 3.11+, Git, Cargo and the locked syn dependencies are required. No Zed build, GUI or copy of gpui.mbt is needed. `--revision` selects another commit for exploration; changing the retained upstream pin requires reviewing new, removed, renamed and ambiguous IDs.

The denominator is source declarations in **crates/gpui** at the recorded Git revision, not tests run by `cargo test` on a particular host. The scan reads committed Rust blobs independent of the working tree and host cfg. It indexes free functions bearing `test`, `gpui::test`, `crate::test` or `gpui::property_test`, including ignored and cfg-gated declarations and explicitly named `#[test] fn` declarations inside `proptest!`. It does not expand arbitrary macros, enumerate doctests, count property seeds, inspect downstream consumers, or cover sibling platform crates. Cargo example targets (explicit and auto-discovered) form a separate population. A test declared in an example is still a test. Example lines point to the entry file, not a fabricated assertion.

IDs use repository-relative file plus function name (or Cargo example name); duplicate IDs fail generation rather than overwriting a row. Git blob, line and revision locate the declaration. Domain is a module routing hint. Capabilities record only recognizable harness/property requirements and audited scalar geometry; `unassessed` is not `unsupported`. Portability is similarly conservative. `oracle` describes where an expectation could be obtained, not whether a Rust binary has executed. No test is excluded merely for needing a platform; to keep example targets out of the test denominator their `exclusion` is `example-not-test`.

All inventory rows start `NOT_RUN`. Historical links join the catalog's `web/examples.json` by exact upstream path, not by name alone. Neither a linked adapter nor old observations prove a result against this revision. Runtime verdicts belong in a separate report joined by upstream ID.

## Requested categories

`category` groups a row into the fourteen behaviors the frontier tracks: lifecycle, context/ownership, scheduling, layout/geometry, element lifecycle, input routing, focus/key bindings, scrolling/dragging, text, scene, rendering, window lifecycle, IME, and accessibility. It is derived from the module and, for `src/elements/`, from the subdirectory. A module outside those behaviors stays `null` rather than being forced into a wrong category; the report counts those rows as `unclassified`. IME and accessibility have no rows at this pin because the crate exposes no test declarations there, not because they were dropped.

## Obtaining the upstream checkout

The pin is `990565e563c9973425dac6dd72606b0d2dd9e21f`. A sparse, read-only checkout is enough:

```sh
git clone --filter=blob:none --no-checkout https://github.com/zed-industries/zed ../zed
git -C ../zed sparse-checkout set crates/gpui
git -C ../zed checkout 990565e563c9973425dac6dd72606b0d2dd9e21f
```

The generator reads Git objects for that revision, so local edits cannot change the inventory. A different or missing revision fails instead of regenerating a different denominator.
