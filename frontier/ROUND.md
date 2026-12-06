# First portable frontier round

The question for this lane is how many discovered upstream Rust test declarations have corresponding observations on each portable MoonBit target. It is not how many assertions pass in the existing headless or native suite.

## Audit and integration

| Repository | Audit checkout |
|---|---|
| gpui-mbt/gpui.mbt | `4d542f6595043788d267680b457fea1158c1e4f7` |
| gpui-mbt/gpui-conformance | `711584ee421157f6f9fab86f76ed9b7277ea5bc5` |
| zed-industries/zed | `990565e563c9973425dac6dd72606b0d2dd9e21f` (oracle pin) |
| f4ah6o/duckdb.mbt | `1f6e319d89cf6f23d350980cfd64925af3c37590` |

During implementation Zed advanced to `1a3f9de444956e28a311aba3ed87ccc0086626eb` without changing `crates/gpui`; DuckDB advanced to `c68b3f875565d1ca670d16669aa94aaff7806ed8`. Neither silently changes this round's pin. [Candidate PR 224](https://github.com/gpui-mbt/gpui.mbt/pull/224) was open, not merged, at `8186e19efc3cefc8bcdc6b9be8a8773e868760a0`. The release ledger on main still has twelve pending gates. This lane does not certify release readiness or require merging that branch.

The existing catalog, layout/scene adapters, retained platform evidence and native runners retain their own revisions. Discovery links matching example paths to the catalog, not to a new PASS. Layout replay requires a renderer tree and platform setup; rectangle algebra does not. The first recording method was a source-sliced Rust runner. It has been replaced by a build of the real crate; see [ORACLE.md](../ORACLE.md). The candidate adapter still invokes production methods, and neither side is a production dependency.

DuckDB's cumulative SQLLogicTest ledger keeps imported steps even when unsupported. Its expectation recorder rejects disappearing files and pass drops; rendering a report cannot bless a new expectation. This lane takes those two mechanisms, not the SQL parser: stable upstream declaration IDs define the denominator and candidate PRs replay previously recorded inputs against immutable oracle output. Recording is separate from replay. Vendored input and reference digests bind repositories without pulling a moving branch into the PR path.

## First behavior change

Closed geometry intentionally accepts a point on the far edge. Pointer dispatch does not. Before the fix, pressing a button at `(180,50)` with bounds `(20,30,160,40)` armed it. The regression failed on JS before sharing the half-open pointer predicate between button and element code. This is a candidate button regression verified against an upstream geometry contract, not a Rust button parity claim.

Strict overlap is also distinct from nonempty closed intersection. Empty bounds are identities for `join`, not for `union`. The candidate keeps its original geometry operations. The two imported test declarations correspond to 17 probes; seven additional contains probes exercise a source contract, not a third upstream test. No pre-fix trace was retained for the two missing methods; their baseline is not counted as a measured mismatch.

## Reproduce

See [reference procedure](../BOUNDS_REFERENCE.md) and [discovery scope](INVENTORY.md). For a clean candidate, run from the suite root with a sibling candidate checkout:

```sh
set -eu
rev=$(git -C ../gpui.mbt rev-parse HEAD)
out=_build/frontier/$rev
for family in bounds-intersects bounds-join bounds-contains pixels-to-i32; do
  for target in native js wasm wasm-gc; do
    python3 ../gpui.mbt/scripts/replay_bounds_intersects.py --target "$target" \
      --family "$family" --report "$out/$target-${family#bounds-}.json"
  done
done
python3 scripts/frontier_report.py --candidate-revision "$rev" --reports "$out" --output "$out"
```

Keep immutable snapshots under `frontier/history/<candidate SHA>/`. Each target has its own denominator. A missing upstream test observation is NOT_RUN, not UNSUPPORTED. Examples and supplemental cases are listed separately. Logical scene behavior, rasterized pixels, synthetic events, native integration, physical-device evidence and specification-only extensions must not be added to this geometry numerator. The scalar pixel conversion in `test_pixels_to_i32` is counted; rendering is not.

## Measured result at `efe4693`

| Target | PASS | MISMATCH | NOT_RUN | Probes |
|---|---:|---:|---:|---:|
| native | 570 | 0 | 67 | 594 |
| js | 570 | 0 | 67 | 594 |
| wasm | 570 | 0 | 67 | 594 |
| wasm-gc | 570 | 0 | 67 | 594 |

Compatibility is 570/637 by the published denominator: seventy-nine raw-probe declarations, four hundred ninety-one test assertions whose expected orders are translated from executed upstream tests. That number is low on purpose: it counts discovered upstream test declarations, not the probes that replay. The seven `Bounds::contains` probes do not raise it because no upstream test declaration covers them. The app-entity family adds `test_entity_creation` with four probes.

## Keymap bindings

The tenth family covers four `keymap.rs` declarations. The candidate now has
`Keystroke`, `KeyBinding`, and `Keymap` with context-depth precedence,
insertion-order tie-breaking, `NoAction` suppression, and pending multi-keystroke
input. Twenty public-resolution cases agree on all targets. The `binding_enabled`
depth checks from `test_keymap` are observed through the public resolution results
(which action appears), so this family records behavior rather than the private
method's numeric depth.

### Journal suspend clock and state properties

The journal-writer family was extended to twenty-seven declarations with the
suspend clock (notified transitions, unnotified suspend detection and jitter
thresholds), a dropped interrupted poll, and three property tests: presentation
sealing exactly once at arbitrary delays, occupancy union and fold
apportionment, and the writer state model across turn/frame/runnable
transitions. The previous 310/637 snapshot was archived under
`frontier/history/legacy-source-slice/` because this reference changed.

## Interactive events and text-input forwarding

The input-hot-reload family models interactive on_events delivery,
multi-modifier gesture suppression, text-input configuration forwarding and
notification state changes. Four declarations are assertion observations bound
to executed upstream tests.

## Core uniform-list, executor and image conversion

The core-async-image family models uniform-list item tops past the f32 precision
boundary and nearest visible ranges, foreground executor task submission, and
image conversion outcomes (EXIF rotation, BGRA order, animated WebP frame
metadata). Seven declarations are assertion observations bound to executed
upstream tests.

## Core semantics: timeouts, paths, text and macros

The core-semantics family models timeout/no-op outcomes, balanced path
endpoints, text measurement probe/paint behavior and reuse, IntoElement string
children, text! macro id stability and actions! group sizes. Six declarations
are assertion observations bound to executed upstream tests.

## SVG animation transforms

The svg-animation family models quarter-turn rotation matrices without
re-rendering, per-value easing (EaseOutQuint scale with linear alpha),
heartbeat amount samples and the scene animation frame interval. Four
declarations are assertion observations bound to executed upstream tests.

## SVG renderer sizing and font ownership

The svg-renderer-state family models requested and aspect-constrained SVG sizes,
a displacement-map render size and center alpha, gzip intrinsic size, measured
text width invariants, font-byte ownership accounting, fallback-face caching
counts and split-glyph parsing. Eight declarations are assertion observations
bound to executed upstream tests.

## Window frame and inspector state

The window-frame family models windows opened during draw, re-armed pending
next-frame callbacks and inspector ownership per window. Three declarations are
assertion observations bound to executed upstream tests.

## Anchored overlay positioning

The anchored-position family models snap-to-window clamping, scroll-independent
positioning, and attach-side selection with margin snapping for submenu,
dropdown and centered placements. Four declarations are assertion observations
bound to executed upstream tests.

## Div gestures and scroll alignment

The div-gestures family models scroll-handle alignment to the child start edge,
mouse-down-out suppression under an active prompt, touch tap release behavior,
pan/cancel suppression and long-press tooltip visibility until release. Six
declarations are assertion observations bound to executed upstream tests.

## Animation builder chains and schedules

The animation-state family records builder parent chains and rendered delta
sequences for capped hand-off, cap replacement, synced steps and step
replacement. Six declarations are assertion observations bound to executed
upstream tests.

## Threaded dispatcher scheduling

The threaded-dispatcher family models idleness with queued work and undue
timers, one-batch main task draining, background handoffs, run-until readiness,
re-queued main work, timer firing and cancellation wakeups. Eight declarations
are assertion observations bound to executed upstream tests.

## Standalone modifier observation and input preference

The modifier-observation family models standalone modifier release interception,
observer notification, raw modifier handler suppression, pending modifier
resolution, combined shortcut behavior and pending-input observer counts. The
input-preference family models character-input/key-binding preference,
rechecking after interception and consuming interceptors. Nine declarations are
assertion observations bound to executed upstream tests.

## Pending key input and timeouts

The pending-input family models multi-key input accumulation, replay on timeout,
shorter-binding dispatch, timeout start when a binding becomes ambiguous,
pause/resume owners and timeout reset when the binding advances. Eleven
declarations are assertion observations bound to executed upstream tests.

## Window paint geometry

The window-paint family models device-pixel snapping for cover bounds, empty
spread/inset shadow shapes, fractional content masks, and underline exclusion
columns with mask/opacity preservation. Five declarations are assertion
observations bound to executed upstream tests.

## Window focus handles, root sizing and visible bounds

The window-focus family models focus-handle release cleanup, per-window blur on
handle drop, focus-listener dispatch, auto/explicit root sizing and
fully-visible bounds from visual viewport and insets. Six declarations are
assertion observations bound to executed upstream tests.

## Native view focus, routing and paint state

The native-view-state family models focus/platform binding, reserved and pending
binding routing before the view, hit testing through occlusion, mouse press
capture, background repaint, paint order, attachment lifetime, cross-window
visibility and composition ending. Eleven declarations are assertion
observations bound to executed upstream tests.

## Taffy layout cache invalidation

The taffy-cache family models cache-key invalidation for measured leaves, text,
rem size, scale factor and font additions, plus node-id reuse, hidden elements,
root detachment, style restoration and node eviction. Ten declarations are
assertion observations bound to executed upstream tests.

## Div hover, focus, and layout interactions

The div-interaction family models hover transitions from pointer movement,
layout changes and key presses, modality-independent hover, group-hover
transitions, content-sized grid columns, tab-group focus traversal, fractional
padding snapping, and pre-frame item scrolling. Nine declarations are assertion
observations bound to executed upstream tests.

## Keyboard activation and tooltip state

The keyboard-activation family models the focus generation stamped on
activation key-down, clearing by intervening key events, space/enter
equivalence, and modified-key rejection. The tooltip-state family models the
waiting/visible lifecycle, custom show delay, cancellation by scroll, clipping,
target movement, owner removal, and mouse leave. Fourteen declarations are
assertion observations bound to executed upstream tests.

## List insets and event routing

The list-insets family models row geometry from borders/padding, inferred list
width, autoscroll overshoot clamping, padding-change remeasurement, scrolls
dropped after reset until the next paint, and child scroll propagation stops.
Seven declarations are assertion observations bound to executed upstream tests.

## List remeasurement

The list-remeasure family models fraction-preserving remeasure, item-local
offset preservation, shrunk-item clamping after scrolling, width-change
remeasurement, and scrollbar drag with a frozen maximum as content grows. Six
declarations are assertion observations bound to executed upstream tests.

## List scrolling and follow-tail

The list-scroll family models the logical scroll anchor, follow-tail re-anchoring
as items grow, pause/re-engagement at the bottom, user and scrollbar scrolling,
scrollbar drag with growing content, bottom-aligned offsets, and scroll_by
distances. Twelve declarations are assertion observations bound to executed
upstream tests.

## Window events and input sequences

The window-events family models display additions/changes/removals and window
display observers, bounds-observer window opening, deferred native close,
cursor styles during drag, and standalone modifier pending-input timeouts. Six
declarations are assertion observations bound to executed upstream tests.

## Window state and observers

The window-state family models cached/platform visibility, change-only
visibility observers without frame wakes, fullscreen toggling and bounds
observers, scale-factor preservation across resizes, deferred appearance
delivery, and unsupported raw handles. Six declarations are assertion
observations bound to executed upstream tests.

## Frame demand and render loop

The frame-loop family models idle-window frame demand wake accounting, parked
render-loop compositor callbacks, presentation waits, and callbacks queued
during a frame. Four declarations are assertion observations bound to executed
upstream tests.

## Frame pacing and limits

The frame-pacing family models the frame pacer deadline/tolerance and cadence
recovery after stalls, plus minimum frame interval combination across power
modes and thermal states. Four declarations are assertion observations bound to
executed upstream tests.

## App lifecycle, notifications, and path prompts

The app-events family models lifecycle and memory-warning subscriptions,
notification identity and same-tag replacement, delivered/dismissed
notification state, response handler replacement and re-entrancy, and path
prompt response/cancellation. Eight declarations are assertion observations
bound to executed upstream tests.

## Animation timeline scheduling

The animation-timeline family models queued frame callbacks, timer-driven capped
renders, stepped animation deadlines, chain hand-offs that shorten the active
animation list, and synced phases shared across elements. Four declarations are
assertion observations bound to executed upstream tests.

## Image fit and asset caching

The image-fit family models object-fit cover/contain geometry, corner-radius
clamping, stale frame-index clamping, and zero-frame paint. The asset-cache
family models cached-load observation, deduplicated loads, completion
notification, pending cancellation, replacement, and stale-worker rejection.
Ten declarations are assertion observations bound to executed upstream tests.

## List viewport queries

The list-query family models uniform-row list measurement, logical scroll top,
scroll-to-end, and the painted viewport bounds used by `item_is_above_viewport`
and `item_is_below_viewport`, including definitive answers for zero-height
viewports and `None` before layout. Seven declarations are assertion
observations bound to executed upstream tests.

## Window image atlas budget

The window-atlas family models the image atlas cache: frame paint recording,
inactive-tile eviction over the byte budget, animated-frame eviction thresholds,
LRU ordering, retained texture-byte accounting, cached paint after image drop,
and scale-factor key eviction. Seven declarations are assertion observations
bound to executed upstream tests.

## Underline exclusions and content masks

The window-underline family reproduces device-pixel snapping for underlines at
the tested scales, exclusion column filtering over adversarial permutations,
content-mask segmentation with nested opacity, and empty content-mask snapping.
Four declarations are assertion observations bound to executed upstream tests.

## Touch and back gestures

The window-touch family models long-press timer scheduling, capture requiring
prevent-default, replacement-touch stale timer isolation, movement/end
delivery only to captured long presses, resolved-touch cancellation, touch-drag
capture, and nested back-gesture hit testing. Six declarations are assertion
observations bound to executed upstream tests.

## Spring playback and animation frames

The animation family models spring playback with the shared spring solver
(retarget preserving velocity, pause/resume, stop/resume without velocity,
cancel/completed endpoints, reduced motion) and explicit pending-frame
accounting, plus delta-animation frame counts and reduce-motion static frames.
Seven declarations are assertion observations bound to executed upstream tests.

## Application state

The app-state family models system window tab-group membership and dragged
ordering, restart path/argument capture, app borrow diagnostics and origins,
observer counts, and the single active missing-glyph callback slot. Eight
declarations are assertion observations bound to executed upstream tests.

## Profiler property cross-checks

The profiler-properties family compares the interval sealer against an
independently written reference sealer under arbitrary batching, the hang
detector against the threshold/blocking-work formula over deterministic
duration sets, and the serialized frame-skipped incident fields. Three
declarations are assertion observations bound to executed upstream tests.

## Test-app harness and core lifecycle

The app-harness family models a minimal test application: a counter entity in
one window, window scale factor and viewport, global storage, and shutdown.
The core-lifecycle family models the layout cache retaining shared text and
releasing unheld layouts after three frames, plus element identity equality,
hashing, accesskit ids, path equality, display strings, and default identity.
Six declarations are assertion observations bound to executed upstream tests.

## Path winding, signed-zero identity, and hang boundaries

The path-winding family models rectangle binning into nine tiles, clip
visibility of the interior tile, overflow skipping at extreme device extents,
and rejection of non-finite outlines. The core-identity family canonicalizes
signed zero before hashing pixels and glyph parameters and models an empty
render image. The hang-boundaries family checks that a late platform signal
with a completed skip seals nothing and that a hang crossing the frame deadline
keeps its task-poll contributor and presentation association. Nine
declarations are assertion observations bound to executed upstream tests.

## Journal writer and interval sealer

The journal-writer family reproduces the foreground journal writer state
machine — turn nesting, idle boundaries, pending-frame deadlines, small-poll
folding and flush points, frame skips, window closure, visibility and power
transitions — together with the pure interval sealer's boundary handling,
event cap, loss accounting, and occupancy apportionment. Twenty-one
declarations are assertion observations bound to executed upstream tests.

## Journal ring and SVG font resolution

The journal-ring family reproduces the bounded foreground journal ring with
independent collector cursors, wrap collisions, lost-entry accounting, and
cross-checks against a reference model. The SVG-font family reproduces the
Emoji_Presentation classification used by the renderer, generic family
resolution against bundled faces, and emoji fallback selection. Seven
declarations are assertion observations bound to executed upstream tests.

## Text system and builder helpers

The text-system family reproduces the font-id cache with fallback resolution,
line-wrapper pooling that does not retain the text system, and the bounded
missing-glyph report channel. The builder-helpers family reproduces application
menu builders, the randomized-test seed schedule, and stroke-snapped border
conversion. Eight declarations are assertion observations bound to executed
upstream tests.

## Randomized trees and highlight styles

The randomized-element-tree family reproduces sampled configuration ranges,
deterministic topology shapes (wide/deep/narrow/empty), and stable element
identities across mutations, reorder, insertion, and removal. The highlight
style family reproduces upstream style merging, HSLA color blending, segment
combination, and text-style refinement. Six declarations are assertion
observations bound to executed upstream tests.

## Layered paint scene

The layered paint scene assigns each top-level primitive a drawing order from
the shared bounds store, gives each layer one order (splitting around native
views so what follows covers them), draws nested layers above their parents,
and keeps only the first painted occurrence of each native view. Four
declarations are assertion observations bound to executed upstream tests.

## Hang incidents

`HangIncident::detect` applies three qualification rules — a threshold-length
event, a late presented frame, or a single event at the frame budget when no
frame work is measurable — and `SerializedHangIncident` reports the active
window, busy fraction, seal kind, contributor nesting depth, and active-use
state. The active-use accumulator counts time within a minute of deliberate
input, discarding poll spans interrupted by a suspend. Twelve declarations are
assertion observations bound to executed upstream tests.

## Observer subscriptions and the priority queue

Global observers dispatch over a snapshot: a subscription dropped by an earlier
callback does not fire, self-dropping stops later dispatches, and observers
inserted during dispatch run next time. The priority queue drains high before
medium before low, preserves FIFO within a priority, and terminates waiting
receivers when its sender closes. Seven declarations are assertion
observations bound to executed upstream tests.

## Touch gestures

`OngoingScroll` locks filtered deltas to a dominant axis with an unlock
threshold and timeout. `TouchGestureRecognizer` resolves taps with multi-tap
accumulation, axis-locked pans with predicted-position lead and no false
reversals, post-release momentum based on a least-squares velocity estimate,
and one-shot long-press/touch-drag offers. Both iOS exponential and Android
friction-spline fling physics are modeled. Thirty-seven gesture declarations
are assertion observations bound to executed upstream tests.

## Window profiler

`WindowProfiler` records draw durations, dirty-to-present latency, present
intervals during animations, input latency, and per-refresh-interval frame
classification. Frame events are retained only while tracing and are cleared
when tracing is disabled. Sixteen profiler declarations are assertion
observations bound to executed upstream tests.

## Atlas cache and frame signals

`AtlasState` caches built tiles by key, records backend inserts and removals,
and only caches successful builds. `PlatformFrameSignal` coalesces frame
requests to the earliest timestamp and is a no-op when profiling is disabled.
Five platform declarations are assertion observations bound to executed
upstream tests, run with the feature set that compiles each variant.

## Entity map access tracking

`EntityMap` reserves slots, returns strong and weak handles, records reads in
nested access scopes, drains dropped entities, and snapshots live ids for leak
detection. Five entity-map declarations are assertion observations bound to
executed upstream tests.

## Frame overlay and gradient backgrounds

`DebugFrameOverlay` keeps a rolling frame-duration window and renders the
CUR/1%/10%/MAX/FRAMES readouts with exact column alignment, saturation, and mode
cycling. Gradient paint fills now scale every authored stop by an opacity factor
and report transparency. Seven more declarations are evidence.

## Bounds ordering

`TreeBoundsStore` assigns paint orderings from intersecting bounds, lets a later
bound share an ordering only when its kind is allowed to batch, subsumes nested
bounds, and reuses orderings for disjoint bounds. Seventeen bounds-tree
declarations are assertion observations bound to executed upstream tests. The
paged tier invariants are not reproduced; only the observable orderings,
subsumption counts, and property outcomes are.

## Frame arena

`Arena` provides chunked bump allocation, scope-aware deferred clears, explicit
drop hooks, and generation-checked references. Alignment, capacity growth, and
use-after-clear behaviour match the seven arena declarations, which are
assertion observations bound to executed upstream tests.

## Accessibility focus tree

`A11yTreeBuilder` and `A11yState` track window focus, strict-ancestor gates for
active descendants, duplicate-claim rejection, and focusable registration.
Thirteen accessibility declarations are assertion observations bound to executed
upstream tests; debug panics map to explicit error returns.

## Analytic springs

`SpringConfig` now computes the exact state-transition propagator for
underdamped, critical, and overdamped regimes, plus `step`, `step_ramp`,
`is_settled`, `settle_time`, and sampled easing. `AnimationPhase` interpolates
over arbitrary ranges and `FloatHsla` interpolation follows the shortest hue
path. Eleven spring declarations are assertion observations bound to executed
upstream tests.

## Dispatch tree

`DispatchTree` resolves key bindings against a stack of `KeyContext`s. It
supports action-binding queries, highest-precedence lookup, context-sensitive
unbinds, equal-depth load-order ties, and pending keystroke prefixes. Five
key-dispatch declarations are assertion observations bound to executed upstream
tests.

## Layout cache and HSLA backgrounds

`LineLayoutCache` keys wrapped layouts by normalized width/max-lines/force-width,
so `-0.0` and `0.0` share an entry while different line clamps do not.
`FloatHsla` adds RGBA-to-HSLA conversion and opacity, and the
`color-background` raw probe checks solid background opacity and transparency
through the real crate. Three more declarations are evidence.

## Line-layout wrapping

`LineLayout::compute_wrap_boundaries` and `apply_force_width` are ported:
shaped clusters that span a break opportunity stay together, right-to-left
glyph order uses segment transitions rather than index matches, and forced cell
widths snap base glyphs while combining marks follow their base. Nine
line-layout declarations are assertion observations bound to executed upstream
tests.

## Shaped-line cursor

`ShapedLineCursor` incrementally splits a shaped line at increasing UTF-8
boundaries. It preserves glyph shaping metadata across runs, partitions
decoration runs across chunks, matches repeated `split_at` calls at ordered and
visually reordered boundaries, yields empty pieces for repeated boundaries, and
rejects non-character, backwards, and out-of-range boundaries. Six more
line-splitting assertions are bound to executed upstream tests.

## Shaped-line splitting

`ShapedLine` now has a portable constructor over synthetic glyph runs plus
`split_at`: prefix keeps original positions, suffix rebases to zero, decoration
runs partition at the boundary, and widths/lengths sum. Three line-splitting
declarations are assertion observations bound to executed upstream tests.

## Styled run splitting and accessibility metadata

`LineWrapper::truncate_runs` is now a public utility and reproduces the affix
style vectors. Accessibility nodes carry author id, aria label/value,
placeholder, and numeric range metadata, projected to the committed semantic
node. Three more assertions are bound to executed upstream tests.

## Deferred-activation subscribers

`SubscriberSet` and `SingleSubscriberSet` are new core utilities: pending
subscriptions are invisible to `retain`/`remove` until activation, insertion
during a callback preserves order, and deactivation uses an explicit
`unsubscribe` handle because MoonBit has no deterministic destructors. Four
subscription declarations are assertion observations bound to the executed
upstream tests.

## Grapheme clusters

The wrapper now segments grapheme clusters: combining marks, emoji modifiers,
ZWJ sequences, regional-indicator pairs, CRLF, and prepended characters. Four
grapheme-boundary declarations moved from NOT_RUN to evidence through the
assertion lane, because the upstream tests override the private char-width
cache. The cases use the same unit widths and are bound to the executed
upstream tests by the assertion recorder. Fifty-one exact observations agree on
all targets.

## Wrapper precision, extra columns, and multiline clamps

Six more wrapper declarations are recorded: the extra-column overflow guard
(including full-width emoji and oversized inline elements), middle truncation,
and four multiline truncation declarations whose wrap-count and affix
properties are checked by the recorder. The wrapper now emulates the upstream
`f32` pixel arithmetic bit-for-bit: an exact-boundary wrap flipped only after
converting accumulated widths back through f32 rounding. This is the kind of
divergence the differential probe exists to catch.

## Truncation and styled runs

`LineWrapper` now truncates lines and pre-wrapped text: `Start`/`End`/`Middle`
directions, affix-width accounting, trailing punctuation trimming, newline
handling for multi-line clamps, and run splitting that keeps the affix on the
adjacent style. Eight more wrapper declarations are raw probes: line
end/start with single and multiple runs, plus multiline no-op and
empty-line/newline boundary cases. The suite caught a real portability issue:
MoonBit string indexing is UTF-16 based while the upstream wrapper reports
UTF-8 byte offsets, so slices now translate byte offsets first.

## Line wrapping

The first text-system declarations are in. `text_layout.LineWrapper` takes a
caller-supplied character width and ports the upstream wrap loop: break
opportunities, soft-wrap candidates, continuation indents, element fragments,
emergency wrapping, and grapheme-safe boundaries for the tested scripts. Two
declarations (`test_wrap_line`, `test_wrap_line_break_opportunities`) are raw
probes through the real public `TextSystem::line_wrapper` API with the test
font. Sixteen boundary sequences agree on all targets. Grapheme segmentation is
still scalar-based; combining-mark clusters are not yet covered.

## Float RGBA alpha and opacity

`FloatColor::with_alpha` and `FloatColor::opacity` now match the two `Rgba`
declarations. The probe compares rounded channel values from the real crate, so
the f32/f64 difference is explicit rather than hidden.

## Linux platform window lane

The corpus now has a second oracle host. A Linux CI job installs the pinned
Rust toolchain and Zed's Linux dependencies, builds the real `gpui` crate,
executes the 15 Linux-gated `platform::tests` declarations, and uploads the
reference and provenance. The candidate implements GNOME-style
`WindowButtonLayout` parsing/deduplication/formatting and
`refresh_interval_from_hz`. Fifteen declarations pass, seven of them only
observable on Linux. The report records both hosts and both toolchain records.

## Keymap complete

The final nine `keymap.rs` declarations now pass: pending matches, overriding
prefixes, and all six `possible_next_bindings_for_input` cases. The candidate
gained typed keystrokes (`alt-s->ß`), `possible_next_bindings_for_input`, and
binding indexes in resolution matches. All 24 `keymap.rs` declarations are now
covered.

## Keymap source precedence and unbind

The keymap now models binding sources with `meta` (smaller is stronger) and
`Unbind(action)`. `NoAction` suppression is meta-aware, `bindings_for_action`
hides disabled bindings using context-superset rules, and targeted unbind only
removes its named action. Seven more keymap declarations pass: weaker-source
disabling, same-source context precedence, source precedence sorting,
`bindings_for_action`, and the three targeted-unbind tests.

## Keymap bindings extended

Four more binding declarations now pass without new product code: `test_override_multikey`, `test_simple_disable`, `test_fail_to_disable`, and `test_disable_deeper`. They exercise exact-vs-prefix resolution, equal-context disabling, and the rule that disabling only works at the same or deeper context. Twelve configurations agree on all targets.

## Keymap context predicates

The ninth family covers the ten `keymap/context.rs` declarations. The candidate
now has a `keymap` package with `KeyContext` and
`KeyBindingContextPredicate`: the GNOME-style context parser, the predicate
grammar with `!`, `>`, `&&`, `||`, `==`, `!=`, parenthesized expressions, the
documented precedence table, context-stack evaluation, superset comparison, and
canonical display. 65 raw probes agree on all targets. These predicates are the
foundation for the still-missing keymap and key dispatch.

## Device-pixel rounding

The eighth family covers the three `util.rs` rounding tests. The candidate's
private helper moved into a small public `device_pixel` policy module with
`round_half_toward_zero`, `round_to_device_pixel`,
`round_stroke_to_device_pixel`, `floor_to_device_pixel`, and
`ceil_to_device_pixel`. All 34 assertions agree on all targets. The f32 test is
approximated through the candidate's f64 helper, which the provenance records.

## Hex colors

The seventh family executes the six `Rgba` deserialization tests from `color.rs`
through `serde_json` in the real crate. The candidate parses the same strings
with the new `Color::from_hex` API: `#rgb`, `#rgba`, `#rrggbb`, and `#rrggbbaa`,
including surrounding whitespace and mixed case. Six probes agree on all
targets. This is a raw probe built on the public deserializer.

## Tab-stop ordering

The sixth family covers the ten `tab_stop.rs` declarations. The shared scenarios encode each test's insert, non-stop, begin-group and end-group operations. The candidate builds a live `ElementTree` with focus metadata and moves with `focus_next`/`focus_prev`; the reference orders are translated from the pinned test bodies, and all ten upstream tests are executed before the recording is accepted. All ten orders, reverse orders, wraps and two non-stop anchors agree on all four targets.

Expected orders are not raw observations from a `TabStopMap` probe because that type is `pub(crate)`. This is labelled `gpui-test-assertions` in the report, counted separately from the four `gpui-crate` probe declarations. The limitation is recorded in `results/provenance/tab-stop.json`.

## Oracle migration

The reference is now the real `gpui` crate built from the full Zed checkout at the pin, with `test-support`, using Rust 1.100.1. The recorder runs the original upstream geometry tests before emitting probes and records the toolchain, revision, upstream test run, and dependency locks in each provenance file. Reference observations are value-identical to the retired source slice; only the join NDJSON formatting changed, and the candidate corpus did not move. The pre-provenance snapshots are retained under `frontier/history/legacy-source-slice/` with their counts (3/637 at `6ea456b`, 2/637 at `7fa16ef`).

## Second ingestion

After the bounds fix landed and was replayed, `test_pixels_to_i32` was added as a third family. The upstream method is `f32 as i32`, which saturates and maps NaN to zero. The candidate adapter calls the MoonBit `Double::to_int` conversion it would use, and all seven upstream cases agree on all four targets. The pinned Rust test binary runs the original body before the probes.

The candidate still needs an explicit pixel type; this result covers the conversion contract, not a `Pixels` wrapper. The remaining 634 declarations, including the missing wrapper, stay NOT_RUN.

## Entity lifecycle

The fifth family executes `test_entity_creation` through `TestApp` in the real crate and through `App`/`Entity` in MoonBit. It observes live state, the initial count, the update, and the post-update count. All four probes agree on all targets.

## Next frontier

`TestApp` and `TestAppContext` now work in the oracle, so app and scheduler declarations are reachable. `crates/gpui/src/tab_stop.rs` declares nine ordering tests whose candidate analogue is focus traversal. `crates/gpui/src/util.rs` declares three rounding and device-pixel tests that the candidate's private layout helper partially implements. Those are the next reachable families; none of them changes the count above until a live reference observation exists.
