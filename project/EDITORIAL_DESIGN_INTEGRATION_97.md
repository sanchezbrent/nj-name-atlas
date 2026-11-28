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
