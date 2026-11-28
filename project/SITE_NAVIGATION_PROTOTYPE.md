# SITE-1 — entry and navigation between editions

Stage: separate implementation/local QA complete, pending exact-head GitHub checks
and design review. This branch is stacked on PERF-1 head
`a10c61e25b835d8921c64c88afa1069356e296a7`, which contains accepted UI-1.10 head
`6b62f39ee6e8ad002ce45d451a0257673b79920d`. The earlier two branches and previews
remain intact. No source/reference-panel redesign is included in this checkpoint.

The landing page now follows the atlas's palette, panel shapes and typographic
hierarchy. Its original edition descriptions, guidance, date and two chooser
destinations are preserved. Both editions gain the same home link and native
edition chooser. The current edition is marked with aria-current; the other link
carries the current municipality. Header controls wrap to 44px phone targets.
The original appearance controls remain in place; a dark override follows their
existing theme attribute. Printed editions hide the new navigation and reveal
their original branding. The landing page keeps its original system-theme policy.

## Integration and preservation

The content pin is still checkpoint 23,
`cbc5b9646a866ff03359f94877bc24a130b24d67`. Checkpoint 24,
`726a90d1ef1449f1913aac38db16d805946a71b2`, and main,
`8b5597b728731cd6df4ee470caaedbe7041e1ffb`, are independent rehearsals. No moving
editorial ref is read, rewritten or advanced. Main was read back at the latter
SHA. The editorial release gate remains open independently of all runtime checks.

The site builder validates/composes the existing layout and optional retained
renderer first, then reversibly adds its own interface layer. Removing its exact
navigation block, style, early adapter and ready-selection bridge must recover
the entire edition input. This is stronger than comparison of visible stories:
all embedded bytes, original guards, styles, metadata and CSP are covered. Four
script containers remain in each edition. No CSP permission, dependency, hosting,
browser storage, source workbook or publishing baseline changes.

The adapter starts before the original asynchronous initializer. It initially
accepts a four-digit town from the incoming URL; the destination's existing route
guards handle unknown town codes. Once initialization finishes, the bridge reads
the original state.town and validates against that edition's original profiles.
Pointerdown, focusin and click refresh the relative href without preventing any
native event. This covers default URLs, later selections, new tabs and fast
edition changes during loading. Events are deliberately not carried: the two
editions retain their own event/lesson semantics. No secondary selection or
cross-edition note migration is introduced.

Exactly four generated assets change (landing HTML, its existing stylesheet and
both edition HTML files); .nojekyll, 404.html and robots.txt remain exact. The
seven-asset allowlist does not grow. The separate output owner rejects source
trees and either prior prototype directory. Generated pages, receipts and screen
captures stay outside Git; the receipt and arbitrary files are not served.

## Validation and browser checks

- 43 Python tests pass, including five new boundary/composition tests. The actual
  edition adapter passes 21 assertions with invented identities: fresh selection,
  keyboard/pointer/new-tab activation, no interception, invalid routes and the
  early-route to initialized-selection handoff. The existing 40 layout navigation
  assertions pass. No existing test or source guard is relaxed.
- Four final compositions pass their selected content commit's own project/script
  checks, 16 invented-storage notebook assertions and corpus guards: checkpoint
  23 with UI-1.10, checkpoint 23 with UI-1.10/PERF-1, checkpoint 24 with both, and
  main with UI-1.10. Corpus totals are 5,941 for each editorial snapshot and 5,921
  for main. A dedicated read-only workflow repeats these compositions.
- The desktop landing page's two whole-card links and the header's home link
  navigate within the project subpath. A default Primary URL initializes Palmyra;
  the switcher reflects #town=0327. Cinnaminson is retained from Primary to Young
  at #town=0308. A native Meta-click opens Young in a separate tab with that town.
- Browser Back restores Primary's #town=0308&event=T1582, reading mode and the
  original opened event details. The destination Young route carries only the
  town. After stepping to Clark (#town=2002), Tab/Enter activates the updated
  Young link and shows Clark there. The original Madison starter still selects
  #town=1417. Notes/notebook controls were not opened or read.
- At 390x844 both edition headers have no horizontal overflow; switch links are
  44px high. Dark Young navigation uses the existing appearance control and
  remains within 390px. Light appearance was restored after testing. Browser
  errors were sampled separately; native touch/assistive technology, enlarged
  text, print/downloads, every source/history path, system-dark landing rendering
  and checkpoint-24 rendered acceptance remain outside this sampled QA.

## Identities and continuation

All SHA-256 values below identify the final local candidate. The receipt includes
upstream composition and complete source/output identities for all seven assets.

| Input/output | SHA-256 |
| --- | --- |
| Site builder | `1b28c81c40b5981014a62f9281a7dec50208c496f91ec72b986e63c93e23c3ad` |
| Edition adapter | `a19ae7b2a690cab2f503df18f9d4c5974a079acd933918e1d641b506cb5aaf1e` |
| Edition CSS | `1505cda03dfa3c9692ed06edbca73a93d7d7173c4757cf3994c6394a8fd29161` |
| Landing CSS | `d6a59480b366e104f6475985e110875028acd1df06b380f91c448b2a92b77a87` |
| Landing HTML, all four rehearsals | `7573956754818ec6779f420fbdf6a4c8d199b0ebc0db11dc587014291b773109` |
| Landing stylesheet, all four | `2d3b04a05e4bcfa9c8ddc5c1277c254e3a9d20625261cde815d48fa1cd13e24a` |
| CP23 Primary + retained renderer | `e897e44bdc9e5c5286f82c98033f9f4bda9cf10ac53005aa1eaa1303a80db4a0` |
| CP23 Young + retained renderer | `34aadc988fcdd167f6f76eafeb6c2dd91b8e2c0eac18155f38ad7654048c352d` |
| CP23 Primary + original renderer | `664a417fc4367dea57e71afe2cb96a800b0ab9eab794322575b34f9672852dda` |
| CP23 Young + original renderer | `968a8f8e325cf0c14d12d6806c26a1d85cb2b3b70473b8506208a4517fa6f98d` |
| CP24 Primary + retained renderer | `75d0fd5cce1826a9d779a96c92b5b196d5d6b2921793c59c85b7f43c68a13696` |
| CP24 Young + retained renderer | `a56c6665e87313fccdaced030e8a8c40ef25234548fb1158f4b091c7d8aec7cc` |
| Main Primary + original renderer | `f86d244a4802e456e52073ec5dd9b638767ba5c36ccf22c8cd80770b81a3cc60` |
| Main Young + original renderer | `3c136578296a5ebe712886b06273bdbac7fb698d0e41e3f7c8672e3823a677ed` |

Implementation/local QA is complete; exact-head CI and design review are recorded
in the draft PR. Stop at SITE-1. Remaining agreed stages are design acceptance,
PERF-2, deliberately selected editorial integration with fresh browser acceptance,
then separately scoped packaging/release/live readback. Provisional active work:
30–60 minutes for a bounded UI revision, 2–4 hours for PERF-2 and 45–90 minutes
for selected-source integration after inputs are ready, excluding waits. Editorial
completion/publication have no ETA from this site checkpoint. The publication
standard and open remediation register remain unchanged.
