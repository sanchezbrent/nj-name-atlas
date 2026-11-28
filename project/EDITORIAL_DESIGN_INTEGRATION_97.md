# Integration 97 intake and mapping — 28 November 2026

Pinned content: `a8e1cc3bf2d449ec79c238a1d7357141fac10a46` (content-bearing checkpoint 97: `4536f510acb4eaf96abff69a47f0a180c9e140df`). Pinned design/tooling: `0ffe7866e19bf15318a5fcc5c8dd1590cf1171f9`, including SITE-1 `77a35bb5f0384f46c43e207cafb7e82caf6f4b25`, PERF-1 and UI-1.10. Live heads matched at intake; main remains `8b5597b728731cd6df4ee470caaedbe7041e1ffb`.

| Component | Source and integration contract | Evidence required |
| --- | --- | --- |
| Landing and shared header | Source edition descriptions and native links; SITE-1 landing CSS and header overlay | Two edition cards, native home/edition links, town-only switch, Back/event restoration |
| Primary finder and map | Current profiles/search aliases/IDs plus UI-1.10 markup/CSS/navigation adapter | Search/index, map and reading return, hover/focus, phone controls, north/south towns |
| Both map renderers | PERF-1 four bounded reversible replacements; original geometry, guards and selection ownership | 92 source-specific comparisons, rendered map/selection/filter tests |
| Primary reader and Young adaptations | Current public projection, 14,681 explicit proposals; separate edition corpora | Source scripts/data restored exactly by contracts; 5,944 runtime assertions; sampled rendered paragraphs |
| History, journeys, sources and routes | Existing town/event IDs, qualified dates, citations and deep-panel controls | Keyboard/Escape/focus, source URLs and town/event deep links in both editions |
| Discovery | Ten eligible stops, eleven connections and 36 held items per edition | Current discovery checker; held items stay held; Young hidden tour availability reported |
| Young activities and notebook | Current guarded activities; original notebook controller/storage key | 16 invented-storage assertions; no existing browser profile or notes |
| Publishing assets and CSP | Seven-asset allowlist; four presentation assets change; three passthrough assets | Exact before/after asset map; no committed baseline, dependency, storage or CSP change |

Implementation plan: change only the separate rehearsal selection to the full current editorial commit. Preserve the original prototype content pin. Generate a new candidate outside every checkout; run selected-source checks with only a disposable asset fixture, then fresh nonpersistent Chrome contexts in both editions at 1440×1000 and 390×844, light/dark. Save actual outcomes and limits privately and a sanitized checkpoint publicly. Do not copy older prototype HTML into docs/.

Research authority, C57 seals, Review27 mappings, uncertainty, aliases, citations and all source holds remain unchanged. Human/publication sign-offs are zero; release BLOCKED. No workbook or historical-source interpretation, private archive transfer, merge or deployment is included. Production asset/content/copy baselines remain exact. The next separately scoped milestone is review of the combined draft and remaining acceptance gaps, followed by any explicitly reviewed production packaging; full release has no reliable ETA.

## Checked combined candidate

The existing tool now selects checkpoint 97's current public projection. A fresh combined candidate is available locally for review. All four presentation changes are generated from that source; no older prototype content is copied into it. The original checkpoint-23 design pin, seven production assets, committed asset/content/copy baselines, correction manifest and runtime safeguards remain unchanged in Git. The tool retains its INTEGRATION-1 orchestration label; this source-refresh checkpoint is INTEGRATION-97.

See [the seven-asset before/after evidence](../prototypes/editorial-integration/checkpoint-97-evidence.json) before considering any future baseline rebase. Landing HTML, existing styles and both edition HTML files change in generated output; the other three assets pass through exactly. The layout adapter and reversible PERF-1/SITE-1 transformations are unchanged. No dependencies, assets, CSP permissions, schema, storage keys or hosting/build requirements are added. A disposable validation fixture alone receives the proposed presentation hashes.

The combined candidate passes its selected source's 26 Python tests, six syntax checks, 16 invented-storage notebook assertions, 5,944 runtime assertions, strict scanner at 0 primary / 0 Young, and 92 source-specific renderer comparisons. The design checkout passes 47 Python tests, 40 layout-navigation and 21 edition-navigation assertions. Negative preservation and private-boundary tests remain active.

Fresh nonpersistent Chrome contexts on the actual combined candidate pass **353 content interactions** over 16 town/edition/layout cases (Stafford, Surf City, Tuckerton and Wantage; 1440×1000 and 390×844), plus **87 design interactions**. The latter cover landing keyboard entry, map/index/search, filters/zoom and retained SVG nodes, reading/focus return, native home/edition navigation, Back/event restoration, Primary tours, guarded Young activities, browse light/dark, northern hover and southern preview at 960×500. No page JavaScript errors were recorded. Thirty-six screenshots were captured; ten received agent visual review. Two existing hidden Young-tour availability limits remain explicit; that UI was not forced. Discovery data preserve ten active stops, eleven connections and 36 held items per edition.

## Status and checkpoint boundary

Research authority and source holds are unchanged; no historical source was newly inspected or adjudicated. Export uses the existing reviewed projection. Editorial retains 14,681 proposals and separate Young adaptations, C21/C57/179 Review27 bindings, town/event identities, qualified dates, aliases and source links. Earlier 564/564-per-edition text and cumulative targeted rendered ledgers retain their distinct scopes. This new build has bounded fresh QA, not statewide rendered acceptance. Human/publication sign-offs remain **zero**.

Implementation: source selection, component mapping and the checked combined preview are complete. Testing: the checks above pass with the recorded limits. Release: **BLOCKED**, unmerged and undeployed. No authority workbook, sealed checkpoint, existing notes/profile or deferred archive transfer was touched. Private archive recovery remains incomplete and private Pages remains disabled.

Stop at this combined-draft checkpoint. The preview is usable for review now. Remaining milestones are owner review of this integrated design, any scoped corrections and broader acceptance, then separately authorized production asset/baseline packaging, release and actual-host readback. Allow provisionally 30–60 active minutes for a bounded correction/check checkpoint after feedback, excluding review/access/CI waits. Full integration and publication clearance have no reliable ETA. Physical devices, assistive technology, formal contrast, external source sites, native print/downloads and the live host remain unverified here. PERF-2 is separate and was not started.
