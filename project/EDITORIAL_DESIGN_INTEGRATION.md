# INTEGRATION-1 — combine saved editorial and design checkpoints

Stage: integration tooling and local rehearsal complete; exact-head CI and
candidate browser checks are recorded in the draft PR. This is a preparation
checkpoint. It does not merge either path, finish editorial acceptance or release
the website.

## Current source refresh

The rehearsal manifest now selects [checkpoint 97](EDITORIAL_DESIGN_INTEGRATION_97.md) at `a8e1cc3bf2d449ec79c238a1d7357141fac10a46`. That record contains the component mapping, current fresh QA and seven-asset evidence. The original INTEGRATION-1 checkpoint-88 evidence below is retained as history; publication remains blocked.

## Selected inputs and result

The saved editorial input is [PR #5 checkpoint 88](https://github.com/sanchezbrent/nj-name-atlas/blob/f8d58de77ec3caa022a415ece178e354412f7496/project/PUBLIC_COPY_CHECKPOINT_88.md),
`f8d58de77ec3caa022a415ece178e354412f7496`. The design input is SITE-1,
`77a35bb5f0384f46c43e207cafb7e82caf6f4b25`, which includes UI-1.10 and PERF-1.
Both inputs are immutable; the integration manifest selects a rehearsal snapshot,
not a moving editorial branch or publication-approved source.

The combined candidate passes the selected editorial snapshot's own project,
script, content, source, correction and notebook checks. Its 26 Python tests,
16 invented-storage notebook assertions and 5,944 corpus assertions pass. The
selected strict scanner reports zero candidates in both editions. PERF-1 also
passes 92 comparative assertions using this editorial input's actual original
runtime and data, rather than the older files in the design checkout.

The original source scripts and embedded data are preserved by the existing
layout contract and reversible performance/site patches. The output still has
seven assets, with four changed presentation assets and three exact passthrough
assets. Every asset has a before/after hash in the generated integration receipt.

There are no shared changed paths between these saved editorial/design inputs
relative to main `8b5597b728731cd6df4ee470caaedbe7041e1ffb` (108 editorial paths,
25 design paths). Each rehearsal also simulates Git's merge into a tree object;
a conflict stops the rehearsal. This does not move refs or change any index or
worktree. Clean Git composition and passing runtime checks still require review
of the rendered candidate.

## Repeat the handoff

Use Python 3.10+, Node.js 22+ and Git with `merge-tree --write-tree` support.
There are no dependencies to install. The normal integration command is:

```sh
python3 scripts/rehearse_editorial_integration.py --output-dir /tmp/atlas-integration-88 --serve
```

Open `http://127.0.0.1:8944/nj-name-atlas/`. The output must be a **new** directory
outside every Git checkout. A failed check removes the staging directory and
leaves no partly validated candidate. Saved candidates and earlier previews are
never overwritten. Only the seven site assets are served; receipts, arbitrary
files and validation fixtures are not exposed.

For the final editorial handoff, fetch the saved commit read-only, then select it
explicitly. Do not resolve a moving branch name inside the build:

```sh
git fetch origin FULL_40_CHARACTER_EDITORIAL_SHA
python3 scripts/rehearse_editorial_integration.py --source-ref FULL_40_CHARACTER_EDITORIAL_SHA --output-dir /tmp/atlas-integration-final
```

The generated `integration-report.json` records the selected source, accepted
design checkpoint, actual integration-tool commit, tool/composition hashes,
tracked worktree-change status, simulated Git merge tree, source baselines,
all seven source/output hashes and actual check results. It always records
`publication_cleared: false`; browser acceptance is explicitly not supplied by
the command. A source override has no checkpoint label until its saved record is
deliberately selected in the manifest. The final review should use a clean
committed tool checkout and retain that report alongside its browser evidence.

The source's scripts/tests and public JSON baselines are read into a disposable
fixture. Only that fixture's asset baseline describes the proposed UI bytes;
its content/copy baselines and correction maps remain exact. The source's own
checks and strict scanner execute against the composed pages. No reader fields,
guards or scanner rules are changed to make a new source pass. Changed runtime
anchors, a source/baseline mismatch, unsafe output paths, Git conflicts or any
failing selected check stop the rehearsal for review.

## Keep the two paths independent

- Editorial continues in PR #5. This work does not write its branch, status
  records, correction maps, source files or baselines. No workbook is processed.
- Design checkpoints remain in PRs #7, #8 and #9. Their original checkpoint-23
  pin and previews remain intact. The new integration PR is stacked on #9 and
  adds orchestration, CI and a handoff record, with no additional browser code.
- The combined output is a disposable candidate, not a second editorial source.
  Never copy an older prototype HTML file over the final editorial edition.
  Always regenerate from the deliberately selected editorial commit.
- Original source/date/lesson guards, uncertainty, citations and notebook
  semantics/storage key are retained. Tests use invented storage only. Existing
  user notes are never read, migrated or transmitted.

## Final integration and release path

1. Record the finished editorial commit and its actual acceptance status. Retain
   editorial questions/holds; an agent's clean scanner is not human acceptance.
2. Advance only the integration rehearsal manifest to that full commit in a
   reviewed change, then rerun the composition, selected-source checks and CI.
   This does not advance the original design pin.
3. Review the newly generated candidate in both editions: representative long and
   short stories, desktop/phone, light/dark, map/index, keyboard and browser Back,
   town/event links, history, source and lesson controls. Preserve stated limits.
4. Prepare the separately scoped release branch from current main. Preserve
   intervening edits. Review the tooling stack in order (#7 → #8 → #9 → this PR)
   alongside the independent editorial PR. Generate final website assets from
   the selected editorial snapshot; review their before/after asset evidence
   before any real baseline change. Do not concatenate whole-page versions or
   resolve content conflicts by choosing an older prototype file.
5. Only after editorial/design acceptance and separate release authorization,
   finish publication checks, merge/deploy and perform actual-host readback.
   Confirm deployed asset identities against the reviewed candidate. None of
   those release actions is performed by this rehearsal.

## Validation scope and continuation

The design checkout passes 47 Python tests, including four new boundary tests for
immutable sources, protected/saved destinations and failed-build/check cleanup.
Its existing 40 layout and 21 edition-navigation assertions pass. The dedicated
read-only integration workflow repeats the recorded selected-source rehearsal
and interface/renderer checks, then checks that publishing files, baselines and
the original pin were not modified. No generated HTML or receipt is uploaded as
a CI artifact. Historical prototype workflows retain their original scope.

Local browser checks on this combined input cover Cinnaminson's event link,
native edition switching and Back restoration; search and select Westville;
390px map/reading layouts; and Young Explorers light/dark navigation. These are
integration samples, not statewide rendered acceptance. Original desktop hover,
focus and source/lesson paths retain their earlier design QA; full print,
downloads, native assistive technology, touch and final-source acceptance remain
outside this checkpoint's certification. No user notebook was opened or read.

Stop at INTEGRATION-1. The combined preview is usable for review now. Remaining
milestones are the finished editorial handoff and acceptance, selected-final-source
browser QA, any separately requested PERF-2 work, release packaging and separately
authorized publication/live readback. Provisionally allow 30–60 active minutes
for the next source refresh and bounded integration/browser checkpoint, excluding
CI/review/access waits. Broader final acceptance and publication have no fixed
ETA; PERF-2 remains a separate 2–4 active-hour estimate and is not included here.
The publication standard and open remediation register continue to apply.
