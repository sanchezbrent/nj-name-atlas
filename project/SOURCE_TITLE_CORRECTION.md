# Hanover source-title correction

The owner selected publication of this checked correction on November 30, 2026,
after its bounded implementation review. [Publication evidence](source-title-release-evidence.json)
records authorization and unchanged asset identities; merge, deployment and
actual-host readback are tracked in [issue #4](https://github.com/sanchezbrent/nj-name-atlas/issues/4).
No publishing instruction supplies statewide human editorial acceptance.

The bibliography title for source S1495 is now “The Making of Morris” in Hanover
(town 1412, NJM-0444), in both editions. A source-access workflow annotation is
removed from the public title. This does not verify the source or resolve its
role in event T2971. Author attribution, unknown publication information, source
IDs, URLs, citation associations and every historical qualification remain exact.
All source questions and holds continue. Human editorial sign-offs remain zero.

## Scope and build evidence

The [hash-bound correction manifest](production-copy-corrections.json) records
two explicit title fields. [Before/after evidence](source-title-correction-evidence.json)
records their identities, eight required derived context bindings and all seven
asset identities. The evidence was saved and the exact semantic differences
checked before writing candidate asset baselines. Exact earlier wording and
source-access review records remain in private continuation evidence.

Only the two edition HTML files change. Both corrected views regenerate the
story, sidebar, view and Review27 context guards. All 564 reader records, the
other 563 town views in each edition, all 179 category decisions, event dates,
search aliases, source URLs and deep-link IDs remain exact. Discovery retains
ten active stops, eleven connections and 36 held items per edition. Young keeps
its separate adaptations, lessons and notebook semantics.

`scripts/build_production.py` first composes the immutable editorial input with
the existing design adapters and checks the original accepted Primary hash.
It then applies the separate correction, refusing stale field hashes or story
and category context. It recovers every original byte outside the two compressed
data owners. `scripts/check_design_build.py` reproduces all seven corrected
assets and checks the new four-hash baseline for each edition.
The correction layer uses a fixed gzip OS header byte so macOS and Linux
produce identical packed bytes. Decoded payload identities stay separately checked.

`public-copy-baseline.json`, `public-copy-corrections.json`, the C21/C57 content
baseline and the November 28 release evidence remain unchanged.
`production-copy-baseline.json` binds those frozen records to the current
correction manifest and supplies only payload, projection, editorial-binding and
overlay-binding identities. It cannot replace reader, source or category
semantics. There are no new assets, dependencies, runtime features or storage keys.

## Verification and limits

The scanner now recognizes a narrow source-access workflow construction that
the prior rules missed. Regression checks preserve ordinary historical prose
and reject stale source-title, story, category and correction-context bindings.
A scanner pass remains a heuristic result, not source verification or editorial
clearance. Fresh rendered QA must use this corrected build in both editions,
desktop/phone layouts and light/dark themes, with keyboard/focus, search, sources,
journey, deep-panel, event-route and eligible tour coverage.

Local checks pass: 81 Python tests, six syntax checks, 5,952 runtime assertions,
16 notebook assertions, 92 renderer assertions, 40 navigation assertions and
21 edition-link assertions. All seven assets reproduce and strict scanning
finds zero candidates in both editions. Fresh browser QA passes 205 paired
content/navigation checks and 115 Young feature checks, using fresh contexts
and invented notes. Another 49 checks confirm the affected T2971 citation route,
served candidate hashes and corrected link focus in both themes. This is bounded agent coverage, with no physical-device,
assistive-technology, formal-contrast, native-print/download or external-source
acceptance. It adds no statewide human sign-off.

The earlier draft and review checkpoints performed no merge or deployment.
The prior live build `baff55671f32fd18795c74ec4d6655b83b0a8156` remains the rollback
input. The owner subsequently selected the publication/live-verification milestone.
Research is unchanged; export and implementation contain the scoped correction;
editorial acceptance remains pending. Publication work is provisionally 10–20
active minutes excluding CI/access waits, with actual outcomes recorded in issue #4
and private continuation evidence. Stop after publication/readback; no additional
historical research is included. Statewide human acceptance and source adjudication
have no reliable ETA.
