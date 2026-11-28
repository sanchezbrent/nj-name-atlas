# Entry and edition navigation prototype — SITE-1

This separate presentation layer builds on accepted UI-1.10 and optional PERF-1.
Its branch is stacked on the performance draft; it does not change either earlier
prototype branch, editorial PR #5, publishing files, baselines or content pin.

```sh
python3 scripts/build_site_navigation_prototype.py --retained-map --verify --output-dir /tmp/atlas-site-site1 --serve --port 8943
```

Open `http://127.0.0.1:8943/nj-name-atlas/`. Python 3.10+ and Node.js 22+ suffice;
there are no install/build dependencies. Omitting `--retained-map` tests the same
site layer over the accepted layout with the original renderer. The default
content remains checkpoint 23, `cbc5b9646a866ff03359f94877bc24a130b24d67`.
A deliberate `--source-ref FULL_40_CHARACTER_SHA` rehearses another completed
source without moving that pin. Do not build from a moving editorial branch.

The landing page uses the atlas's cream/green palette, rounded panels, sans serif
headings and whole-card links. Original edition descriptions, note guidance,
date and chooser destinations are retained. It loads no fonts or new assets.
Its existing system appearance behavior is preserved.

Both editions gain a shared home link and edition chooser, with the current
edition marked and omitted from the tab order. The other edition remains an
ordinary relative link; native new-tab activation and browser Back still work.
The incoming four-digit town route is reflected before asynchronous atlas
initialization. Once ready, a read-only bridge supplies the original current
selection and validates it against the original profiles. Three delegated
listeners refresh the link before pointer/keyboard activation; none intercepts
navigation. No storage, note access, network call or selection mutation is added.

Only the town crosses editions. Events, filters, reading position and lessons
retain each destination edition's original behavior. Event IDs are not assumed
to mean the same thing in both editions. A source event URL remains in browser
history and opens through the original route handler when returning.

The builder composes existing layout/performance tooling in a disposable directory,
then adds two bounded runtime insertions, one inline style and one navigation
block per edition. Removing these exact additions must recover every input byte,
including data, guards, original markup/styles and metadata/CSP. Both editions
retain exactly four script containers. There is no external resource dependency.

The output has exactly the existing seven assets. Four generated files change:
`index.html`, `styles.css` and the two edition HTML files. The other three stay
exact. Source files under `docs/` and committed asset/content baselines never
change. Owned output directories must be outside Git; the builder rejects the
layout/performance previews, unmanaged directories and symlinks. Its own receipt
is not served. Generated HTML/screenshots remain local, not CI artifacts or a
second content source. Do not publish this draft content.

Run `python3 -m unittest discover -s tests -v`, `node tests/site_navigation.mjs`
and the four compositions in the dedicated site-navigation workflow. Every
`--verify` uses that content commit's own project/script, fake-storage notebook
and corpus checks in a disposable fixture. Proposed asset hashes exist only in
that fixture; original source baselines remain exact.

[The SITE-1 record](../../project/SITE_NAVIGATION_PROTOTYPE.md) contains identities,
actual browser checks and limits. Implementation/local QA is complete and GitHub
checks/design review are recorded in the draft PR. Stop at this checkpoint.
Remaining stages are design acceptance, PERF-2 and deliberately selected editorial
integration, then separately scoped packaging/release/live readback. Provisional
active work: 30–60 minutes for a bounded UI revision, 2–4 hours for PERF-2 and
45–90 minutes for selected-source integration after inputs are ready, excluding
waits. Editorial completion and publication have no ETA from this prototype.
The [publication standard](../../project/PUBLICATION_STANDARD.md) and
[open remediation register](../../project/PUBLIC_COPY_REMEDIATION.md) still govern.
