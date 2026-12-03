# GPUI reference oracle

The portable corpus is recorded by building the real `gpui` crate from a full
Zed checkout, not by extracting a source slice. Zed is pinned at
`990565e563c9973425dac6dd72606b0d2dd9e21f`; the recorded toolchain is Rust
1.100.1 on `aarch64-apple-darwin`.

## Why a full checkout

Cargo workspace resolution, feature flags, platform crates, and dependency
versions are part of the reference behavior. The earlier source-slice runners
compiled a copied `geometry.rs` fragment. They produced the same three
families, but they could not execute `TestAppContext`, could not reach app
semantics, and silently depended on a hand-maintained line map. They are
removed. The oracle now links `crates/gpui` with the `test-support` feature from
the pinned workspace and its lockfile.

## Recording

```sh
rustup toolchain install 1.100.1 --profile minimal
git clone --filter=blob:none https://github.com/zed-industries/zed ../zed
git -C ../zed checkout 990565e563c9973425dac6dd72606b0d2dd9e21f

export RUSTUP_TOOLCHAIN=1.100.1
export CARGO_HOME=$PWD/.cargo
export CARGO_TARGET_DIR=$PWD/.oracle-target

for family in bounds-intersects bounds-join bounds-contains pixels-to-i32 app-entity color-hex; do
  python3 scripts/record_gpui_oracle.py --zed ../zed --family "$family" \
    --cases "${family//-/_}_cases.json" \
    --output "results/$family-reference.ndjson" \
    --provenance "results/provenance/$family.json" \
    --tests-log "_build/oracle-tests-$family.log"
done
```

The recorder refuses a dirty checkout and a revision other than the pin. It
materializes the probe crate in `_build/gpui-oracle` from
`adapters/gpui_oracle/`, uses the committed `Cargo.lock`, builds
`--locked`, runs the probe binary, and only then runs and validates the
original upstream tests before writing the reference file:

```sh
cargo test -p gpui --lib --locked -- geometry::tests::
```

Three tests pass and 513 are filtered out. The canonical test-outcome digest,
the exact test names, and the `cargo`/`rustc`/host versions are written into
each provenance record. The raw log may be kept as a CI artifact; it is not
hashed because timings and build lines are not reproducible.

## App runtime smoke

`adapters/gpui_oracle/app_smoke.rs` creates an entity, subscribes to its event,
emits it, and reads the notification count through `TestAppContext`. The
committed record is `results/provenance/app-smoke.json`; it asserts
`entities=1 notifications=1 observed=1`. This proves the oracle can execute
GPUI's app runtime, not only geometry.

`adapters/gpui_oracle/app_entity.rs` uses `TestApp` to execute the
`test_entity_creation` sequence: create an entity with count 42, read it, update
it by one, and read 43. That family is counted in compatibility.

## Linux-only platform evidence

`platform::tests` is compiled only on Linux. `.github/workflows/platform-window-linux.yml`
checks out the same pinned Zed revision on `ubuntu-24.04`, installs the recorded
Rust toolchain and Zed's Linux dependencies, records `platform-window`, uploads
the reference/provenance, and diffs them once committed. The macOS job skips this
family; the report records both hosts.

## Test-assertion recordings

A few upstream behaviors are only reachable inside the crate. `tab_stop.rs` keeps
`TabStopMap` private, so an external probe cannot call it. For those declarations
the lane translates the test's operations and expected orders into
`tab_stop_cases.json`, runs the pinned tests with

```sh
cargo test -p gpui --lib --locked -- tab_stop::tests::
```

and accepts the recording only when the executed test set matches the case set.
`record_util_assertions.py` uses the same lane for the private rounding helpers
that the public `device_pixel` policy now exposes.
The provenance kind is `gpui-test-assertions`; it records the source path, source
digest, test names, toolchain, and the limitation that the orders are translated
assertions rather than raw method output. The report counts these separately from
`gpui-crate` probe declarations.

## Evidence binding

Each `results/provenance/<family>.json` contains:

| Field | Meaning |
|---|---|
| `kind` | `gpui-crate` |
| `zed_revision` | exact checkout revision |
| `zed_clean` | the checkout had no tracked or untracked changes |
| `gpui_features` | `["test-support"]` |
| `toolchain.rustc` | full `rustc -V` line |
| `toolchain.cargo` | `cargo -V` line |
| `toolchain.host` | host triple |
| `upstream_tests_passed` | the original test binary ran and passed |
| `upstream_tests_sha256` | digest of the sorted passing test names and counts |
| `upstream_tests_ran` | the three upstream test names |
| `oracle_lock_sha256`, `zed_lock_sha256` | dependency lock digests |
| `cases_sha256`, `reference_sha256` | corpus and observation digests |

The candidate manifests in `gpui.mbt/tests/conformance/` copy the revision,
toolchain, test command, and provenance digest. Replay rejects a manifest
without a `gpui-crate` oracle, a revision mismatch, a failed test flag, missing
`test-support`, or an incomplete toolchain string.

## Cost and CI

A cold build downloads the Zed dependency graph and compiles `gpui`. The first
recorded run took 6m51s for `cargo check` and 18.6s for the test profile after
that, with the dependency cache warm. CI runs it on `macos-15`; the portable
candidate replay remains a separate, fast, Rust-free PR gate.

## Limits

The oracle covers behavior reachable from the public `gpui` API on macOS. It
does not establish Linux/Windows platform behavior, GPU pixels, live input, or
accessibility. It builds the pinned dependency graph but does not assert that a
different host would produce identical floats.
