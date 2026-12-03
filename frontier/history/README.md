# Retained snapshots

Directories named by a 40-character candidate SHA are rebuilt by CI from their own replay reports. Each replay report binds the manifest, corpus digest, reference digest, and the vendored `gpui` oracle provenance.

`legacy-source-slice/<sha>` holds snapshots whose replay schema predates the current oracle binding. The first three used the retired source-slice recorder; `197c423` used the full-build oracle but predates vendored provenance digests; `328a3cb`, `eb267ed`, and `fe73fed` predate the mixed probe/assertion report schema. All are kept as history and are not rebuilt. The progression ledger still lists their counts.

The current oracle record names the pinned Zed revision, Rust toolchain, upstream test run, dependency locks, and a reference digest recomputed from the committed provenance. CI rejects a report whose oracle block disagrees with that file.
