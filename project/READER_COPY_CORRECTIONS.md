# Approved reader-copy corrections — December 2, 2026

The [third reader-flow checkpoint](FLOW_CHECKPOINT_03.md) adds 369 approved
fields across twelve towns in both editions. The cumulative manifest contains
774 distinct fields. Earlier corrections, evidence and frozen baselines remain
intact. This is the first twelve-town checkpoint of run 2.


The [second reader-flow checkpoint](FLOW_CHECKPOINT_02.md) adds 276 approved
fields across twelve towns in both editions. The cumulative manifest contains
405 distinct fields. All earlier corrections and evidence remain intact; the
exact correction/reversal mechanism below remains enforced. This release
finishes the authorized 24-town run.


The [first reader-flow checkpoint](FLOW_CHECKPOINT_01.md) adds 82 approved fields
across eleven towns in both editions to the previous 47. The cumulative manifest
contains 129 distinct fields; earlier evidence and the Dennis/Panktoe wording
remain preserved. The sections below retain the prior release history.

The [Panktoe identification follow-up](PANKTOE_CONTEXT.md) revises two Dennis
paragraph replacements and adds two supporting-note fields at the owner's
request. The cumulative manifest now covers 47 distinct fields. Its new evidence
records the four changes against the previous Dennis release.

The [December 7 Dennis Township batch](DENNIS_READER_COPY.md) extends this
correction mechanism with 31 owner-approved fields. The original 14 corrections
and their evidence remain preserved. The sections below describe that first batch.

The owner reviewed each proposed change in context and selected one combined
publication. The [correction manifest](production-reader-corrections.json)
records 14 approved fields across 13 towns: eleven summaries, the South Toms
River timeline heading in both editions, and one East Rutherford paragraph.
Warren's story wording remains unchanged in both editions. Ordinary factual
modifiers within the other stories remain outside this batch.

The owner refined the writing preference to focus on headings and short
descriptions, and asked for a later review of story flow and vague explanatory
copy. That broader review follows this scoped release. This correction does not
claim statewide editorial clearance or resolve any research question.

## Reproduction and protected history

The existing production builder composes the pinned editorial source and design,
then applies the existing Hanover title correction. It now applies a separate
reader-copy manifest using the existing correction mechanism. No individual
wording decision requires a new hardcoded transformation.

The new layer checks the complete input and output payload hashes, the original
text, each exact field path and the manifest identity. Only explicitly listed
reader fields are permitted. Changed summaries also update their matching
public profile summaries and derived story/sidebar/view guards. Three category
context bindings update; all 179 category decisions remain exact. No affected
Young lesson requires a changed binding.

The checkers reverse only the approved corrections and validate the recovered
payload against its prior exact identity. They then apply the original frozen
reader baseline and all 14,681 earlier proposal checks. Current identity hashes
cannot override the frozen reader, factual, source or category baselines.
The [semantic and asset evidence](reader-copy-evidence.json) records the exact
differences and all seven asset identities before the candidate baselines moved.

Only the two edition HTML assets change. Renderer and navigation code, the map,
discovery, lessons, notes/storage behavior, sources, event records, date
qualifications and five other website assets remain unchanged. The original
C21/C57 baseline, public-copy baseline/proposals, Hanover correction manifest
and earlier release evidence remain byte exact.

## Checkpoint and release status

Implementation and local checks are complete: 89 Python tests, 5,980 runtime
assertions, 16 notebook assertions, six syntax checks, seven reproduced assets
and zero strict-scanner candidates. Rendered review covers all 14 selected
fields in both editions, with desktop light and narrow-screen dark copy checks.
Scanner results and bounded rendered coverage do not certify statewide prose.

Review decisions were saved individually; the first
twelve municipalities and the final thirteenth municipality form separate saved
review checkpoints within the authorized run. Publication and live readback
follow the checked pull request.

The remaining release milestones are PR checks, merge, Pages deployment and
actual-host verification. Provisional remaining active work is 10–20 minutes,
excluding external CI/deployment waits. The broader flow review has not started;
its scope and usable editorial checkpoint follow this release. Statewide human
sign-offs and all existing source holds retain their previous status.
