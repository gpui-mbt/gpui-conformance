# Retained snapshots

Directories named by a 40-character candidate SHA are rebuilt by CI from their
own replay reports. `legacy-source-slice/<sha>` holds the three snapshots
recorded before the reference oracle became a full GPUI build. They are kept as
history but are not rebuilt: their replay reports bind reference files produced
by the retired source-slice adapters. The progression ledger still lists their
counts; no compatibility number changed when the oracle was replaced.

The current snapshots are bound to a `gpui-crate` oracle record that names the
pinned Zed revision, Rust toolchain, upstream test run, and dependency locks.
