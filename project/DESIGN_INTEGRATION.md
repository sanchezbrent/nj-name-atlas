# Design integration — reviewed content candidate

November 28, 2026. Start here when combining the completed public-copy work with
a new design prototype. The candidate is available in [draft PR #5](https://github.com/sanchezbrent/nj-name-atlas/pull/5)
on `fix/public-copy-structural-20261119`. Read the current PR head before starting
and preserve any newer work.

The [live atlas](https://sanchezbrent.github.io/nj-name-atlas/) still serves `main`.
This candidate has not been merged or deployed. **Publication remains BLOCKED.**

## Content baseline

[Checkpoint 97](PUBLIC_COPY_CHECKPOINT_97.md) completes agent text review and
cumulative targeted rendered QA for **564/564 towns in each edition** across all
21 counties. No unsampled towns remain. Earlier browser checks retain their
original scope and limits; cumulative coverage does not imply uniform testing or
human acceptance. Human/publication sign-offs remain **zero**.

The content-bearing checkpoint is pinned at
`4536f510acb4eaf96abff69a47f0a180c9e140df`. Later handoff documentation can advance
the branch without changing the candidate's website files or payloads.

All **14,681 copy proposals** remain preserved: 14,669 main and 12 auxiliary;
7,457 primary and 7,224 Young Explorers. C21 factual authority, sealed C57
originals and completed rewrites, all 179 Review27 mappings, dates including
fractional forms, uncertainty, event associations and source/citation identities
remain protected. The current public projection includes the explicit reviewed
copy proposals. An older raw export or frozen narrative input is not a substitute
for that projection.

All source questions and holds continue. Historical source verification and
adjudication remain separate work. Original research, exact before text and
process records stay in the private research companion.

## Files to carry into the design

| Input | Role |
| --- | --- |
| `docs/primary/index.html` | Complete primary edition, embedded data and guarded runtime |
| `docs/young-explorers/index.html` | Separate Young adaptations, activities and notebook behavior |
| Other five allowlisted files in `docs/` | Edition chooser, styles, error page, robots and Pages marker |
| `project/asset-baseline.json` | Approved identities of all seven publishing assets |
| `project/content-baseline.json` | Frozen municipality, narrative, source and category bindings |
| `project/public-copy-baseline.json` | Reviewed candidate projection identities and blocked release state |
| `project/public-copy-corrections.json` | Explicit public copy proposal manifest |
| `scripts/` and `tests/` | Integrity, public-boundary, date, source, category and notebook safeguards |

Use both editions' current reviewed fields, source lists and historical-name
search aliases. Retain town/event identifiers and deep-link behavior. Keep the
ten active discovery stops, eleven connections and 36 held items per edition,
including their evidence and eligibility bindings.

The existing site is self-contained. Compressed data and category overlays have
identity checks; changing presentation must not silently drop or rebuild them
from stale content. New assets, baseline changes or a different build structure
need an explicit scope and before/after evidence map.

## Integration sequence

1. Read both repositories' `AGENTS.md` files and their required documents, the
   [publication standard](PUBLICATION_STANDARD.md), [current state](CURRENT_STATE.md),
   [remediation register](PUBLIC_COPY_REMEDIATION.md) and checkpoint 97.
2. Identify and pin the new prototype's actual repository/branch/commit or local
   files. Preserve its work separately. Its contents have not been reviewed by
   this remediation handoff.
3. Create an isolated integration branch or worktree. Compare the prototype's
   content model and UI with this candidate; record a component-to-data mapping
   and any proposed changes to asset or runtime contracts before implementing.
4. Integrate the design while keeping current reviewed content and both editions'
   evidentiary qualifications. Keep private fields out of HTML, scripts, JSON,
   exports and hidden panels. Do not regenerate public copy from private originals.
5. Run the checks below and fresh browser QA against the actual integrated build.
   Recheck phone layout, keyboard/focus, search, sources, journeys, deep panels,
   town/event routes and both themes. Earlier screenshots do not accept a new UI.
6. Save a checked draft with exact input commits, change/evidence map, private
   continuation and remaining gates. Publication requires its own sign-off and
   actual-host readback.

Keep original notebook semantics and storage keys. Use fresh nonpersistent browser
contexts and invented notes only; never inspect or migrate existing notes.
Authority workbooks and sealed checkpoint folders remain unchanged. Keep deferred
archive transfers outside design integration.

## Checks and remaining gates

From a checkout of the candidate, with Python 3.10+ and Node.js 22+:

```sh
python3 scripts/check_project.py
python3 -m unittest discover -s tests -v
node tests/notebook.mjs
node tests/corpus.mjs
python3 scripts/audit_public_copy.py --strict
```

Checkpoint 97 passed project/source/schema checks, 26 Python tests, six script
syntax checks, 16 notebook assertions and 5,944 runtime assertions. Strict scan:
**0 primary / 0 Young**. [Its CI run](https://github.com/sanchezbrent/nj-name-atlas/actions/runs/46184278987)
passed every step. The last four-town browser run passed 353 interaction checks
over 16 town/edition/layout cases; 24 captures and a recorded visual sample are
retained privately.

Young's existing hidden tour selector has two recorded availability limits; its
tour UI was not forced or accepted. Source websites, live-host QA, formal contrast
auditing, physical-device testing and human/publication acceptance are not
certified by these results. All source holds continue. A changed UI needs fresh
acceptance, even when content identities remain exact.

The current draft is reviewable now. No further town-sampling checkpoint remains.
Prototype inspection and integration mapping should be the next bounded
checkpoint. Provisionally allow 30–60 active minutes once the prototype is
available, excluding access, review and execution waits; reassess after inspection.
Full integration and statewide publication clearance have no reliable ETA yet. Track continuation in
[issue #4](https://github.com/sanchezbrent/nj-name-atlas/issues/4). Both PRs stay
draft; no merge or deployment is part of this handoff.
