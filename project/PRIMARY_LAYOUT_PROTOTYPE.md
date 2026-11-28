# Primary layout — UI checkpoint 1

November 23, 2026. **Interactive local prototype; no production change.**

Latest revision: **UI-1.8**, phone map navigation and clearer map-area actions; see the addenda below.
The original UI-1 evidence and hashes remain recorded as that checkpoint.

The interface and editorial paths remain separate. Editorial PR #5 owns copy,
source questions and its checkpoint sequence. This UI branch owns only the
prototype overlay, deterministic composition tool, boundary tests and its CI job.
The existing editorial branch, PR descriptions, issue #4 and private recovery
records were not written. Existing Young starter placement PR #6 remains separate.

## Recorded starting points and changes

- Production/main base: `8b5597b728731cd6df4ee470caaedbe7041e1ffb`.
- Preview content pin: completed public-copy checkpoint 23,
  `cbc5b9646a866ff03359f94877bc24a130b24d67`.
- Independent later-checkpoint rehearsal: completed public-copy checkpoint 24,
  `726a90d1ef1449f1913aac38db16d805946a71b2`.

The preview retains checkpoint 23 even though the editorial path advanced during
UI work. Both are draft editorial proposals; neither is publication-cleared.

The design puts search across the top, a map beside a selected-town preview, and
the existing reading view behind a prominent “Read the story” button. Additional
browsing tools remain available in a disclosure. The repeated map summary is
hidden while the identical qualified summary remains in the adjacent preview.
The original origin qualification stays visible. Full narratives, historical
names, dates, citations, source holds and category colors keep their original
renderer/guard logic. No new JavaScript or content rewriting is introduced.

All seven committed website assets and both asset/content baselines are unchanged
from main. The prototype is generated outside Git. It is not copied into docs/,
attached as a CI artifact, hosted publicly, merged or deployed.

## Exact composition evidence

Final overlay SHA-256:
`d82c22428ac3082c85512edb659543c504d122b8302e5f5e41f8f9b0ae635a6d`.

Final builder SHA-256:
`c4a6f2d33d1168f72730183117184ae86a5f43da25d59c49cd45543849f4df08`.

| Committed source | Primary before SHA-256 | Generated Primary SHA-256 |
| --- | --- | --- |
| Main base | `56d590582a0d67a08e6a9d0f071a4f88ecd1b68e4f43e55d50fbb1b0e07c2ef2` | `216e80aabf1448bcef079fa19bd7486d919ae9cee403e670ee98ca799f6d2d8e` |
| Editorial checkpoint 23 | `214ec37440200b149700208985d7b8fbb11feb07983dd26806247322c747633c` | `5e0208241e706390deb5a14a0bfb96a0128ea7467c72437166ed676edb395532` |
| Editorial checkpoint 24 | `9a03dfa9b827ae658102a2d019f24b664b1f4025ec24dedb85c5d7ee8dcc39d4` | `3ac49d6a0d015753cb998f967003540fe998a5fb4cd2602f717f6659411fccf6` |

Each composition preserves all four original script blocks byte-for-byte, including
the full embedded data, category overlay, source/copy guards and all runtime code.
All original style blocks and 186 existing DOM IDs are preserved. CSP and metadata
are exact. Three prototype IDs are added. Six other generated website assets,
including Young Explorers, match the selected source commit byte-for-byte.
The local receipt records the individual script/asset hashes and checks.

The selected commit's own project/schema/source checks, six script syntax checks,
16 isolated notebook assertions and statewide corpus checks pass against each
composed preview: 5,921 runtime assertions for the main base and 5,941 for each
editorial checkpoint. Only a disposable verification fixture receives generated
asset hashes; no committed baseline is changed. These are integrity results, not
copy/publication acceptance.

All 22 branch Python tests pass, including 13 new boundary tests covering changed
runtime/content preservation, upstream UI-label/DOM changes, duplicate IDs,
wrong-edition/repeated application, script introduction and unsafe outputs.
The production-source project, notebook and corpus checks also pass unchanged.
The added CI job composes and verifies all three source snapshots independently;
the existing quality workflow and its safeguards are unchanged. Concurrency is
scoped to this UI PR, so it does not cancel editorial PR checks.

## Browser QA performed

In-app browser against checkpoint 23 on a new loopback origin:

- Browse layout at 320, 390, 768, 900, 1280 and 1600px: no horizontal page overflow;
  top search, two desktop panels and stacked smaller-screen panels work.
- Cinnaminson's qualified summary and disputed-origin note remain visible. Reading
  view opens the full narrative; search/map hide and return correctly. Phone
  reading has no horizontal overflow and story-navigation targets are at least
  44px tall.
- Actual map selection switches Madison to Cinnaminson; zoom changes geometry;
  county/state controls, all seven origin filters, town index and “More ways to
  explore” remain usable. The map retains all 564 municipality paths.
- Historical-name search for Bottle Hill returns Madison. Empty search results
  disable reading and show the existing recovery state; clearing restores towns.
- Origin citation opens references. Its return link focuses
  `atlas-note-0308-1-ref`. A historical-name link opens
  `#town=0308&event=T1582` and expands its event. The name-journey dialog opens and
  closes. Escape returns from reading view to the reading control.
- Light/dark appearance retains readable controls and map/category meaning.
  No browser errors were recorded during these sampled interactions.
- The unchanged Young edition opens Madison's starter lesson and references.
  Existing notes were not inspected, migrated, changed or transmitted; notebook
  assertions use fake storage and invented text only.
- Both edition URLs return HTTP 200. Receipt, traversal and Git-config paths
  return HTTP 404 from the loopback server.

Limits: browser sampling does not certify all 564 stories, every device, native
downloads, printing, assistive-technology behavior or all tours. Checkpoint 24 has
composition/runtime verification, not a new full rendered acceptance pass. The
strict-copy gate and all source/editorial holds remain open. Future source/runtime
changes require fresh composition and browser QA even when the DOM contract passes.

## Integration risks and ownership

| Risk | Required handling |
| --- | --- |
| Older prototype HTML overwrites newer editorial copy | Never copy generated HTML back. Compose from an explicitly selected full content commit; compare every original script/data block. |
| Shared HTML/baseline merge conflicts | UI-1 edits neither. Future integration uses a new branch and a new checkpoint; generate proposed asset hashes from the combined result. Never accept an older whole edition or baseline to resolve a conflict. |
| Editorial advances mid-batch | Keep the preview pin stable. Rehearse later completed commits read-only in separate outputs; no implicit pin updates or editorial pushes. |
| Upstream UI or runtime changes | Stop on altered labels/structure/IDs/scripts contract; reconcile and repeat source-specific runtime plus browser checks. A passing structural check alone is insufficient. |
| Accidental public exposure or notes access | Local-only output outside Git, exact serving allowlist, fresh origin and no storage code. No generated pages in public commits or CI artifacts. |
| Prototype approval mistaken for release clearance | Keep UI, editorial and publication acceptance separate. Preserve strict scanning and source holds; require existing publication sign-off and separately authorized release/readback. |

The executable rehearsal and detailed integration procedure are in
[the prototype guide](../prototypes/primary-layout/README.md). Existing checkpoints
remain immutable recovery points. The eventual combined checkpoint must identify
the exact content commit, accepted UI commit, preservation receipt and acceptance
scope. No workbook or private authority seal is changed for this UI task.

## Stage, next checkpoint and ETA

UI-1 implementation, local QA and source-specific integration rehearsals are
complete. GitHub review/CI status is recorded by the dedicated draft PR. The
usable deliverable is the local interactive prototype plus reproducible tooling.
Research, export and editorial progress remain on their existing path; this UI
checkpoint adds no town reviews or publication sign-offs.

Stop at UI-1 for design review. Remaining milestones are a bounded UI revision if
requested, selection of a completed editorial snapshot for integration, a new
combined checkpoint, combined acceptance and separately authorized release/live
readback. Provisional active work: 30–60 minutes for a bounded UI revision and
45–90 minutes for a source-specific integration rehearsal, excluding waits.
No editorial completion or publication ETA is asserted.

The [publication standard](PUBLICATION_STANDARD.md) and
[open copy-remediation register](PUBLIC_COPY_REMEDIATION.md) continue to govern.

## UI-1.1 — exposed horizontal legend

November 23, 2026. The origin legend now occupies the full width below search.
All seven categories share one row at 1280px and wrap into two columns on narrow
screens. The overlay explicitly overrides the inherited column direction.
The legend is a labeled section rather than a disclosure, so the original
runtime's phone-startup disclosure reset cannot hide it. Existing IDs, category
buttons, counts, labels and filtering handlers remain in place. The original
four script blocks and all embedded content remain byte-identical.

Content pin remains checkpoint 23. The builder SHA-256 is
`36374493051188c9698062cb71ebf8628af05d98905880ef79292048e525f76c`;
overlay SHA-256 is
`a74250adc47681bcf7063a84b62dc91e0ceb8337f11b2e919cfb70f793e3318d`.
Generated Primary SHA-256 is
`7141e86ffd9301fedcceec73074f161406491acd2e125a3eb8c0b3a5d1646f4a`;
its source remains
`214ec37440200b149700208985d7b8fbb11feb07983dd26806247322c747633c`.

All 22 Python tests and the composed checkpoint's own project checks, 16 fake-note
assertions and 5,941 runtime assertions pass. Browser checks confirm seven entries
on one desktop row, visible legend after fresh phone loads at 390px and 320px,
two-column phone wrapping, no horizontal page overflow, working filter/reset
and keyboard movement between category buttons. No existing notes were accessed.
The existing GitHub integration workflow will verify main and both editorial pins
on this revision. Published files, committed baselines and editorial work remain
unchanged. The wider UI-1 browser/download/printing limits still apply.

This bounded revision is complete and the updated preview is usable now. Next
milestone is design review; the later integration milestone and provisional
45–90 active-minute rehearsal estimate remain unchanged, excluding waits.

## UI-1.2 — earlier story entry and one default chronology

November 26, 2026. This implements the two proposals recorded in
[the design review](https://github.com/sanchezbrent/nj-name-atlas/pull/7#issuecomment-7194282229).
The content pin, its status, the original UI-1/UI-1.1 evidence and both editorial
recovery points remain unchanged.

### Presentation changes and integration decision

- The existing story card moves before the legend/map in DOM and phone order.
  Desktop uses the same card beside the map. Its original reading button now
  follows the town heading; no story markup or live selection state is cloned.
- The masthead and map controls use less space. The preview keeps the original
  complete origin summary, qualification and citation, with fewer boxed labels.
  Related-town links remain in reading view. All seven legend categories remain
  exposed: one row at 1280/1600px, wrapping on smaller screens. On phone the legend
  immediately precedes the map panel.
- The narrative precedes section navigation; the five existing actions become
  quieter text controls with 44px minimum targets. The default chronology retains
  every source record and qualified date, using compact rows with each original
  event's native expansion. The alternate “Names at a glance” grid follows it in
  an initially closed native disclosure. Its complete contents remain available.
- An extra outer accordion around all event records was rejected during
  implementation: the unchanged runtime opens/focuses individual event summaries
  directly and does not open a newly added ancestor. Keeping those entries in the
  visible chronology preserves event routes, timeline jumps and citation returns
  without new JavaScript or an asynchronous focus repair. No curated key-moment
  selection, editorial rewrite, record deletion or sorting was introduced.

### Preservation and automated verification

Builder SHA-256:
`25d03dba6643128b777b7e802b3298ac9df3e63d907ec9d10ce198bb765b0c2b`.
Overlay SHA-256:
`b7dc5df1e6800a44f7615f53cdfee9e3411e3e7533eeec8f78b51b40fd77a7b1`.

| Composed source | Source Primary SHA-256 | UI-1.2 generated Primary SHA-256 |
| --- | --- | --- |
| Main base | `56d590582a0d67a08e6a9d0f071a4f88ecd1b68e4f43e55d50fbb1b0e07c2ef2` | `eacde76c20e150e4c9d3735adacd1c70b660f7799df4ffaf333e2e4667646928` |
| Checkpoint 23, still pinned | `214ec37440200b149700208985d7b8fbb11feb07983dd26806247322c747633c` | `803b309b35c576a4eae00dd970667ca184578c6614fd9de3d51468776f03366d` |
| Checkpoint 24, separate rehearsal | `9a03dfa9b827ae658102a2d019f24b664b1f4025ec24dedb85c5d7ee8dcc39d4` | `3c51b226dd73630f4e5c6f8421aa105b805bf4e76b892d5ddfc46531e7ce2ec4` |

All four original scripts/data blocks, original style blocks, metadata/CSP and 186
existing IDs remain exact/preserved. No IDs are added beyond UI-1's three. Six
other output assets, including Young Explorers, remain byte-identical to their
selected source. The seven committed publishing assets, content/asset baselines,
checkpoint manifest and editorial branch were not changed.

All 22 Python tests pass. Each composed source passes its own project/script,
16 isolated notebook and corpus checks: 5,941 assertions for each editorial
snapshot, 5,921 for main. Required checks against this branch's unchanged published
source also pass. The report-only public-copy scan still reports NEEDS_REVIEW
(21,724 heuristic candidates on this branch's older published source); it grants
no clearance and does not describe new UI defects or the editorial path's latest
coverage. Existing publication holds remain open.

### Browser checks performed on checkpoint 23

- No horizontal page overflow at 320, 390, 768, 900, 1280 or 1600px. The single
  story precedes the map in DOM order; desktop places it alongside the map.
- At 390 × 844, Cinnaminson's heading begins around 574px and its reading action
  around 660px, compared with roughly 1,964px and 1,824px in UI-1.1. Both are now
  in the first screen. The full origin explanation remains below the action.
- All seven exposed legend filters return the original counts and reset correctly;
  Burlington county view, actual map selection of Cinnaminson, historical search
  for Bottle Hill/Madison, the filtered town index, empty-search recovery and the
  disabled reading control in the empty state work.
- Enter opens reading view. Narrative precedes the quieter section links.
  Cinnaminson retains 22 chronology records and Madison eight. The alternate
  glance disclosure starts closed and opens normally.
- Origin note and event-source return links restore focus to their original
  reference anchors. A glance link opens/focuses T1582; a fresh
  `#town=0308&event=T1582` URL opens the record with the alternate glance still
  closed. Timeline, full-history, name-journey dialog and Escape/return controls
  work. The record chronology has no new hidden ancestor.
- Light/dark phone appearance remains readable. Young Explorers still opens
  Madison with its original adapted summary. Existing browser notes were not
  inspected or changed; notebook assertions use fake storage only.

Local screenshots and validation receipts are stored outside Git. This is sampled
browser QA, not assistive-technology certification, every-device coverage or a
564-story editorial review. Printing, downloads, all tours and checkpoint 24's
rendered acceptance were not retested in this revision. The original integration
risks and release boundaries continue to apply.

### Stage and remaining milestones

UI-1.2 implementation, local QA and immutable-source rehearsals are complete;
the interactive preview is usable. The draft PR records this checkpoint and its
CI status. Research, workbook/export authority and ongoing editorial work remain
on their separate path, with no new content reviews or sign-offs from this UI
revision. Stop here for design review. Remaining milestones are acceptance of the
layout, deliberate selection of a later completed editorial checkpoint, a new
combined integration checkpoint and separately authorized release/live readback.
Provisional active work after review remains 30–60 minutes for a bounded revision
and 45–90 minutes for a selected-source integration rehearsal, excluding waits;
no editorial or publication completion ETA is asserted.

## UI-1.3 — next stories and clearer legend filtering

November 26, 2026. Two bounded presentation changes build on UI-1.2, keeping the
same checkpoint 23 pin and all previous UI/content recovery points unchanged.

- The single existing “Continue exploring” navigation moves directly after the
  narrative, before section tools and chronology. Its two original links become
  cards with arrows, a full-card hit area and a visible keyboard focus outline.
  Cards sit side by side on desktop and stack on phone. Original town choices,
  relationship labels, accessible names, URLs and handlers remain unchanged.
  No story synopsis, inferred relationship or new recommendation data is added.
- The exposed legend adds “Choose a category to filter towns.” A selected category
  has a checkmark, accent border and background wash, driven by the original
  `aria-pressed` state. The original reset button is relabeled “Clear origin
  filter,” remains beside the legend and still clears only the origin selection.
  The builder rejects an unexpected upstream reset label before applying this
  UI wording. The runtime still owns counts, selection and all filtering.

### Preservation and checks

Builder SHA-256:
`a002b758ec845658664c7ff21cba91822b77d80a1e8aef6af9b92a62002addb7`.
Overlay SHA-256:
`5f337604397a0fe00560d3c0aec484ca6d1f8dc5e3172f74605841a43020e16c`.

| Composed source | UI-1.3 generated Primary SHA-256 |
| --- | --- |
| Main base, unchanged | `e3cee9b83ed35ddd2efd5c4f84b2cdb4ba8794d1f3a1cd68fee6a0830e94c8bc` |
| Checkpoint 23, still pinned | `dc6a7c63d3bf2ac8410458882c7d4d444b7de4b32e79043aae6b80497b85e23a` |
| Checkpoint 24, independent rehearsal | `d91ca935dc70fea5ab455d52f1539f55c3e456da634b490b2b03a161d9d8f4bc` |

All original scripts/data and styles remain byte-identical, all 186 original IDs
are preserved, and no IDs beyond UI-1's three are introduced. Metadata/CSP and
the six unaffected output assets remain exact. No new JavaScript, dependency,
storage code or schema is added. Published assets, committed baselines, the pin,
the editorial branch and private authority remain unchanged.

All 22 Python tests and the required unchanged publishing-source checks pass.
Each of the three composed sources passes its own project/script checks,
16 fake-storage notebook assertions and statewide corpus checks (5,941 for each
editorial snapshot; 5,921 for main). The report-only audit on the branch's older
published source remains NEEDS_REVIEW with 21,724 heuristic candidates, unchanged;
this is not publication clearance or a statement of the editorial path's latest
review coverage.

Browser QA on checkpoint 23:

- At 320, 390, 768, 900, 1280 and 1600px, browse and reading views have no
  horizontal page overflow. All seven legend buttons remain visible with at
  least 44px height; desktop 1280/1600px retains one horizontal legend row.
- The two story links have at least 44px height at each sampled width. Their
  container starts 24px after the narrative, ahead of the 22 Cinnaminson chronology
  records. The complete chronology and optional alternate view remain available.
- Enter on Palmyra opens its story in reading view. The existing back link returns
  to Cinnaminson. Clicking the card's arrow area also follows the original link.
  Tab exposes the whole-card focus outline; no duplicate link is added.
- All seven filters select/reset with the original statewide counts. Enter can
  activate a category and the reset. Clearing the origin while Burlington County
  and a Cinnaminson search are set retains both, and hides the origin reset again.
- The new card and selected-legend appearances were inspected on phone in light
  and dark modes. Origin citation/return restores reference focus; the timeline
  jump focuses the original T1582 summary and Escape returns to browse.
- Existing browser notes were not inspected, migrated, edited or transmitted.
  Automated notebook checks use invented text and fake storage only.

Screenshots and validation receipts remain outside Git. The wider prior QA limits
still apply: no new full-corpus rendered/editorial review, assistive-technology
certification, native download/print acceptance or checkpoint 24 browser acceptance
is claimed. Young Explorers is unchanged byte-for-byte; its adapted summary was
last rendered in UI-1.2 and was not separately rechecked in this bounded revision.

### Stage and next checkpoint

UI-1.3 implementation, local/browser QA and immutable-source rehearsals are
complete; the interactive prototype is usable. The draft PR records this
checkpoint and CI status. Editorial/research/export work continues independently,
with no new editorial reviews or publication sign-offs from this revision.
Stop for design review. Remaining milestones are layout acceptance, deliberate
selection of a later completed editorial snapshot, a new combined checkpoint,
combined acceptance and separately authorized release/live readback. Provisional
active work remains 30–60 minutes for a bounded design revision or 45–90 minutes
for the selected-source integration rehearsal, excluding waits; no editorial or
publication completion ETA is asserted.

## UI-1.7 — search and town-index navigation (November 27, 2026)

### Scope and decisions

The user authorized the proposed search/index prototype after explicitly limiting
this chat to site design and navigation. UI-1.6 remains preserved at
`cd39df77f524f211c4042539b7181b4901cd5e70`. Editorial files, the source pin and
both published editions remain unchanged. Live main was read again and remains
`8b5597b728731cd6df4ee470caaedbe7041e1ffb`.

Search and index entries now share a bordered result row with a visible “Read
story” cue. Search gains the existing county/form context. The selected result
has a text marker, inset border, background and `aria-current`; selection is read
from the original runtime. Accessible link names include county context to
distinguish repeated town names. The original match excerpt, index summary,
ranking, filters, twelve-entry pagination and initial-letter controls are retained.
Search uses two columns on desktop and one at 900px and below. Rows wrap without
clipping their text. Initial-letter, view and pagination controls have 44px targets.

One original native link stretches across each row with CSS. No row click
handler, duplicate tab stop, nested control or synthetic selection is added.
For a plain activation already handled by the original link, the adapter calls
the original reading-view function after its selection/route handler. Modified
and middle activations are left alone; their native town URL opens the existing
town destination. No reading URL convention or history interception is introduced.

Return/Escape restores the page position and, for index-origin sessions, its
inner scroll position. It focuses the freshly rendered original result link,
falling back to the existing reading toggle if that result is unavailable.
The original runtime still owns index page, initial, query, county and category.
The adapter retains only in-memory return coordinates and originating link identity.

The bridge adds read-only county/form/current-town access and a call to
`setReadingView(true)`. Two observers watch direct list replacements only;
decoration below each row cannot trigger them recursively. Builder guards reject
changed result-list IDs/types, anchor binding and reading-function signature.
The UI-1.6 exact-extension recovery contract remains: removing only the approved
UI-1.7 extension recovers all four original scripts byte-for-byte. All original
styles, metadata/CSP, 186 IDs and six unaffected assets remain exact. There are
still only three added IDs and nine prototype files relative to main. No data
schema, dependency, storage, analytics, hosting or publication change.

### Reproduction identities

| Component | SHA-256 |
| --- | --- |
| Builder | `48d48d262f9a4c9b677d836744386f17e23b04a2156244e3ec6b4868ada943f0` |
| CSS overlay | `014d4ef7196734f9ba10e7b4f2ffbad4b2cef862f73c42b5bfbf75fafc85f603` |
| Navigation adapter | `ffdbd5b617382ce04342648e561069bf643130ac32a81af9b5744daedc73e848` |
| Checkpoint 23 Primary, still pinned | `fea31e36d045f7212a2c0be50e97fef03278f377e9ed9ae8c8e428b65c061583` |
| Main-base Primary rehearsal | `a5f5a398356d0a25ef52b5d8e4a6508ccfcb248560d72f0711054647b4f2b711` |
| Checkpoint 24 Primary rehearsal | `55e5d836a79239948506991b986405f6d29b307c5feb64ffdce900990857e116` |

### Validation and limits

All 25 Python tests and 32 actual-adapter assertions pass. Added boundary cases
reject result bridge drift; adapter checks cover native modifier behavior, one
cue/context per row, rendered selection, accessible county names, original routes,
handled activation order and result focus/inner-scroll restoration. These tests
use invented values and no browser storage or network. All three final immutable
source compositions pass their own complete project/script, fake-storage notebook
(16 assertions) and corpus checks (5,941 for checkpoints 23/24; 5,921 for main).
Required unchanged publishing-source checks pass. Existing publication holds stay
open; this checkpoint makes no editorial or historical acceptance claim.

Sampled checkpoint-23 browser checks:

- Search and the index have no horizontal overflow at 320, 390, 640, 768, 900,
  1280, 1430 and 1600px. Each rendered result has one link and exceeds 44px in
  height. Initial-letter controls are 44px high. Light/dark phone appearance and
  long result rows were inspected. No text is line-clamped or removed.
- Tab reaches the original result link with a visible outline around its row;
  Enter opens reading and Escape restores focus to that result. Clicking county
  text inside a row also opens its story. Accessible names include county/form.
- On desktop, a coordinate click in Monroe's result on page 2 of 4 enters reading
  at page Y=1193.5 and inner index scroll=900. Return restores those exact values,
  page 2 and focus to the current Monroe result link. W initial filtering and
  disabled pagination boundaries remain driven by the original runtime.
- Burlington + Township search + Indigenous category yields the original two-town
  pool. Cinnaminson opens through its search result; stepping reaches Shamong and
  Escape retains county/query/category/index view with Shamong marked selected.
  Empty search and its original reset action recover all 564 towns.
- Timeline T1582 and the origin citation's return link focus around 160px, below
  the phone toolbar's 137px bottom. A fresh town/event URL opens that earlier
  record in reading view. Young Explorers opens Madison without the overlay.
  Existing browser notes were not inspected, changed or transmitted.

Screenshots, viewport measurements and composition receipts remain outside Git
in the existing local review directory. No generated pages or screenshots are
uploaded as CI artifacts. This is sampled browser QA, not assistive-technology,
native zoom, every-tour, all-history, native print/download or checkpoint-24
rendered acceptance. UI-1.6 map-return evidence remains separately recorded;
future source/runtime integration still requires fresh browser acceptance.

### Stage and remaining milestones

UI-1.7 implementation, local/browser QA and immutable-source rehearsals are
complete; this prototype is usable for design review. Save this checkpoint in
draft PR #7 and stop. Remaining milestones: UI acceptance, deliberate selection
of a completed editorial snapshot, a new combined integration checkpoint and a
separately authorized release/live readback. Editorial work continues independently.
Provisional next active work: 30–60 minutes for a bounded design revision or
45–90 minutes for selected-source integration, excluding waits. No editorial or
publication completion ETA is asserted.

## UI-1.4 — browser annotation refinements

November 26, 2026. The three owner annotations are implemented on the separate
Primary prototype. The checkpoint 23 content pin and all earlier UI/editorial
recovery points remain unchanged.

- The masthead brand now reads exactly “New Jersey Name Atlas.”
- Legend color blocks stretch from the top to the bottom of their own label's
  text lines, including labels with different line counts in the same row.
  Category names, colors, counts and filtering remain owned by the original
  runtime. Below 400px, counts move below labels and padding is slightly reduced
  to prevent awkward word breaks in the exposed two-column phone legend.
- The extra “Find a place. Follow its names. Explore the stories behind them.”
  tagline is removed. The existing question and “Find your town” controls already
  introduce the experience. No historical narrative or editorial proposal changes.

### Preservation and verification

Builder SHA-256:
`32d1369019a1c517f231ded696f9b400ac5bf87566ac8ee01607a1cc3f669ce7`.
Overlay SHA-256:
`91a5bd8014f00175b83b2bf0a91facee00aee597f2279754255f1328119070c3`.

| Composed source | UI-1.4 generated Primary SHA-256 |
| --- | --- |
| Main base, unchanged | `78f61eb557c3346bdbed7f50bccc42860ffce3c9e103829ef5007e500fb73e9c` |
| Checkpoint 23, still pinned | `f53787c278900e79743078b5b33f250f762985623a40477a56405e0e8ebb83c8` |
| Checkpoint 24, independent rehearsal | `c3e687b9826620d9b6883566b35f12511414d524323fd06e6e0df9c63362e217` |

Each composition preserves all four original scripts/data blocks and original
styles byte-for-byte, all 186 existing IDs, metadata/CSP and the six unaffected
assets, including Young Explorers. No new IDs beyond UI-1's three, JavaScript,
dependencies, schema or storage code are introduced. Published assets, committed
baselines, the content pin and the editorial path remain untouched.

All 22 Python tests and required publishing-source project/script, notebook and
corpus checks pass. The final three compositions each pass their selected
source's project/script checks, 16 fake-storage notebook assertions and statewide
corpus checks: 5,941 assertions for each editorial snapshot, 5,921 for main.
The unchanged older publishing source's report-only public-copy audit still
reports NEEDS_REVIEW with 21,724 heuristic candidates. This is not publication
clearance or a statement of the active editorial path's latest coverage.

Browser QA on checkpoint 23 verifies the exact brand and absent tagline at 320,
390, 768, 900, 1280, 1430 and 1600px. All seven legend blocks match their own
label's top and bottom edges (zero measured difference at these widths). Every
button is at least 44px high and there is no horizontal page overflow. The legend
retains one row at 1280/1430/1600px and two columns on narrow phones. Whole-word
wrapping and selected/unselected light/dark appearances were visually inspected.
All seven filters select with their original counts (42, 153, 148, 115, 23, 28,
55), expose the existing reset and clear normally. Selected blocks still match
their labels. Enter opens Cinnaminson's reading view with its 22 chronology
records; Escape returns to browse. The preview is restored to Cinnaminson in
light appearance and the temporary viewport override is reset.

Screenshots, measured rectangles and preservation receipts remain outside Git.
Existing browser notes were not inspected or changed; notebook checks use fake
storage and invented text only. This bounded revision does not repeat the prior
full interaction pass, Young rendered check, checkpoint 24 browser acceptance,
printing/download checks or assistive-technology certification. Prior QA limits
and publication holds remain in force.

### Stage and remaining milestones

UI-1.4 implementation, targeted browser QA and immutable-source rehearsals are
complete. The draft PR records this checkpoint and its CI status. Stop for design
review; editorial, research and export work continue independently. Remaining
milestones are layout acceptance, deliberate selection of a later completed
editorial snapshot, a new combined integration checkpoint, combined acceptance
and separately authorized release/live readback. Provisional active work remains
30–60 minutes for a bounded design revision or 45–90 minutes for the selected-source
integration rehearsal, excluding waits; no editorial or publication ETA is asserted.

## UI-1.5 — search-led finder and clearer map selection

November 26, 2026. This implements the two approved design experiments on the
separate Primary prototype. The content pin and all earlier UI/content recovery
points remain unchanged.

- Search receives the main space. The existing county and town selects move,
  together with their original labels, into a visibly labeled fieldset under
  “More ways to explore.” They use two columns on desktop and stack on phone.
  The disclosure follows search/count in both DOM and visual order, ahead of
  active filter chips and matching results. No CSS ordering or duplicated fields.
- The original runtime already supplies four matching-name links plus access to
  the full matching index. These remain outside the disclosure, so searching and
  choosing a result do not require opening optional menus. Active filter chips
  and reset actions also stay visible when the menus are closed.
- The original selected-town halo grows from 4.5px to 6.5px, and its outline from
  1.5px to 2.5px using the existing theme-aware green accent. The existing
  non-scaling strokes keep that thickness through zoom. Category fill, geometry,
  callout placement, selection, panning and zoom logic remain unchanged.
- Moving the controls is bounded by new upstream label/group/order checks. A new
  negative boundary test proves a later control inserted into the moved span
  stops integration instead of being silently discarded. No runtime patch or
  focus-repair script is needed: the existing direct town-focus path belongs to
  the recent-town clear action inside the same open disclosure.

### Preservation and automated checks

Builder SHA-256:
`5a624c7529229d73e7028fd6ca833aac842eab15fcb127d77896a3dcde9ba984`.
Overlay SHA-256:
`e774298fd8e504da49b17c1cec894a0ab8d2fc48aeeeedd07ba503c735cad10c`.

| Composed source | UI-1.5 generated Primary SHA-256 |
| --- | --- |
| Main base, unchanged | `dc8b0b35374d4d3891f0a0bfe26eac36d1e4948c8d0edf3d0e78d6925e6cf6a9` |
| Checkpoint 23, still pinned | `832fd18d4b2f3492283e2a721809407260310df71b1b633a3e86a0c1ac843fb1` |
| Checkpoint 24, independent rehearsal | `1917fc7857242adbf794ee96d475933831fcfc2c57b6545791de84587f89c16b` |

All four original scripts/data blocks, original styles, metadata/CSP and 186
existing IDs are preserved in each composition. There are no new IDs beyond
UI-1's three. Only generated Primary HTML changes; the other six assets remain
exact. No new JavaScript, dependency, schema, storage code or publication setting.
Published files, committed baselines, the manifest and the editorial path remain
untouched.

All 23 Python tests pass, including the added upstream-control preservation test.
Required publishing-source checks pass. Each of the three final compositions
passes its own source's project/script checks, 16 fake-storage notebook assertions
and corpus checks (5,941 per editorial snapshot; 5,921 for main). The unchanged
older publishing source's report-only copy audit still reports NEEDS_REVIEW with
21,724 heuristic candidates; it grants no publication clearance and does not
describe the active editorial path's current review coverage.

### Browser checks on checkpoint 23

- Closed and open finder layouts have no horizontal page overflow at 320, 390,
  768, 900, 1280, 1430 and 1600px. Original menu labels are visible when open;
  both selects are 46px high. The exposed legend retains its earlier wrapping
  and targets of at least 44px. At 1430px, search is about 1,023px wide, compared
  with about 429px in UI-1.4. At 390px, Cinnaminson's reading action starts around
  495px, still in the first screen. The earlier 660px phone measurement belongs
  to UI-1.2, before the tagline removal; it is not a UI-1.4 comparison.
- With menus closed, Bottle Hill finds Madison through the existing historical
  match and its link works with Enter. Washington returns 43 matches, four
  immediate links and a working full-index action (12 entries on the first page).
  An unmatched query shows zero matches/disabled reading; clearing restores browse.
- The grouped county/town menus select Burlington (40 towns) and Palmyra, updating
  the map and preview together. With the menus closed, county view, actual map
  selection of Cinnaminson and zoom work. The selected outline remains 2.5px
  with non-scaling strokes. Origin-only reset retains Burlington and the typed
  query; visible filter chips identify both while optional menus remain closed.
- Keyboard Tab reaches the disclosure after search; Enter opens it, then Tab
  reaches county followed by town. Clearing the prototype's recent-town list
  focuses the town menu inside the still-open disclosure. Enter opens the existing reading view and
  Escape returns. Cinnaminson retains all 22 chronology records. Origin citation
  return restores its reference focus, and the timeline jump focuses an original
  event summary. A fresh town/event URL opens T1582 (the qualified 1655 record)
  with the alternate glance still closed.
- Phone finder, optional menus and selected-map light/dark appearances were
  inspected. Young Explorers remains byte-identical and opens Madison with its
  original adapted Bottle Hill summary and no prototype overlay. No existing
  browser notes were inspected, changed, migrated or transmitted.

Local screenshots, measurements and receipts stay outside Git. This is sampled
QA; the prior limits for printing, native downloads, assistive technology, all
tours, full-corpus rendered/editorial acceptance and checkpoint 24 rendered
acceptance continue. This revision does not repeat every earlier filter/card test.

### Stage and next milestone

UI-1.5 implementation, local/browser QA and immutable-source rehearsals are
complete; the updated preview is usable. The draft PR records the checkpoint and
CI status. Stop for design review. Editorial/research/export work stays on its
independent path, with no new copy reviews or publication sign-offs here. Remaining
milestones are layout acceptance, deliberate selection of a completed editorial
snapshot, a new combined integration checkpoint, combined acceptance and separately
authorized release/live readback. Provisional active work remains 30–60 minutes
for a bounded revision or 45–90 minutes for selected-source integration, excluding
waits; no editorial/publication completion ETA is asserted.

## UI-1.6 — reading navigation and preserved map views

November 26, 2026. Site design/navigation only, as explicitly scoped by the owner.
Editorial work remains in its separate chat and branch. The content pin, prior
checkpoints, historical wording and both published editions remain unchanged.

### Interaction and implementation

- The original previous/next navigation moves into the reading toolbar and back
  to its map position on exit. It keeps the runtime's matching-town order, filter
  scope, boundary disabling, target town names and focus fallback. Each new town
  opens at the top. The current-town action also returns to the story top.
- The single original “Show on map” action moves from the locator into the same
  toolbar, including on phone. It reveals the selected town using the runtime's
  map framing. “Return to atlas” and Escape restore the entry page position and
  saved zoom/pan after stepping. These are deliberately distinct destinations.
- One original navigation/status/action DOM is reused. The status travels with
  the stepper. In reading view only, CSS reveals the stepper even when the index
  has set its original hidden flag; returning to the index retains that flag.
- A small adapter captures the browse view before entry, handles its click work
  after the runtime's target handlers, and restores after original focus frames.
  Escape restoration runs after the original document handler. Dialog/form or
  already-handled Escape is left alone. It does not prevent default actions,
  intercept history, create selection state, parse content or access storage.
- A narrow bridge inside the existing runtime closure reads/restores numeric
  map viewport state and requests the original selected-town reveal. Restoration
  is skipped if county or browse view changed. The runtime's town/category/filter
  rules, dates, source guards, geometry and original event handlers are retained.
- The toolbar sticks while reading, with measured clearance for focused event
  and source targets. If taller than 200px or one-third of the viewport, it scrolls
  as ordinary content. Controls wrap; phone arrows retain full accessible names.

### Updated integration contract

UI-1.1 through UI-1.5 were CSS/markup-only revisions. UI-1.6 deliberately adds
`prototypes/primary-layout/navigation.js` and its isolated event/viewport tests.
The generated runtime script container now includes that exact approved extension
immediately before its guarded closing scope. There are still four script tags.
The builder requires the known closure, navigation and viewport anchors. Removing
only the exact extension must recover all four original script blocks byte-for-
byte. Changed, removed, duplicated or relocated extensions and changed original
runtime/data are rejected. Negative tests cover these cases. Source checks and
CSP remain intact; the selected source's own project check validates the complete
extended script. Receipts report `original_scripts_identical: false` and
`original_script_bytes_preserved: true` to distinguish these facts explicitly.

Builder SHA-256:
`3e4b8da69540c53ab2ab0e5c7c370dc29fb88b485f9c5b5385bdbeb94a8ab2c3`.
CSS SHA-256:
`0dba42a9e7748f04f264120fa6b9a1aaa5e35255b38e7a59a29b8ec05d2c54c3`.
Navigation adapter SHA-256:
`601058b4bd11e40d9a5c5b215b1265b70735dca3b2995c061094a8c7b3f9ba2b`.

| Composed source | UI-1.6 generated Primary SHA-256 |
| --- | --- |
| Main base, unchanged | `efaef501a4e9fd3eeec15aae83c5d44ca5bc196aba422ec2e75a4202965889aa` |
| Checkpoint 23, still pinned | `f658d608e177ad0daf80c7bfcea691c77d8b6316b3ade648fa9ff0095a2386c5` |
| Checkpoint 24, independent rehearsal | `96831bd1617c3f13b18be28e3fa5c9f254c0d217fdba52704d967c317d1349da` |

All original styles, metadata/CSP and 186 existing IDs remain preserved. There are
no new IDs beyond UI-1's three. The six unaffected assets remain exact, including
Young Explorers. No dependency, schema, storage, tracking or publication change.
Published assets, committed baselines, the manifest and editorial refs are untouched.

### Validation and observed behavior

All 24 Python tests pass. The actual adapter passes 20 isolated assertions using
invented controls, event ordering, scroll values and viewport values. No browser
storage, historical content or network is available to that harness. CI runs it
separately. Required unchanged publishing-source checks pass; each final composed
source passes its own project/script, 16 fake-storage notebook and corpus checks
(5,941 per editorial snapshot, 5,921 for main). Existing publication holds remain
unchanged; these checks grant no editorial sign-off.

Browser QA on checkpoint 23:

- No horizontal overflow at 320, 390, 640, 768, 900, 1280, 1430 or 1600px in the
  reading layout. All five toolbar buttons are at least 44px wide/high. There is
  one stepper and one Show on map control. Light/dark phone appearance was inspected.
- Burlington + Township search + Indigenous origin produces a two-town pool.
  Previous is disabled at Cinnaminson, Next at Shamong; the original focus falls
  back to the current-town action at the boundary. Enter steps and Escape returns
  with county, query and origin intact. Stepping from the town index works while
  retaining its original hidden flag; normal return preserves index view.
- After a real map drag at 1.6×, a coordinate click enters reading at page Y=197.5.
  Four forward steps reach Cliffside Park. Return restores Y=197.5 and the exact
  same fixed municipality's SVG path geometry. Explicit Show on map then reveals
  Cliffside Park and focuses the map control. Earlier locator clicks were excluded
  from scroll comparisons because automation can scroll its target before clicking.
- Phone timeline and source-return focus remain below the sticky toolbar: focused
  T1582/reference top around 160px, toolbar bottom around 137px. Dialog Escape closes
  the name-journey dialog and retains reading view. Earlier event/citation checks
  remain separately recorded; no source or historical text was edited.
- A QA-only copy outside Git enlarges all five navigation controls to 32px and
  the position label to 24px. It has no horizontal overflow at 320, 390, 640 or
  1280px. Tall phone/tablet bars become ordinary scrolling content; the 1280px bar
  fits and remains sticky. At 390px, the focused event starts around 12px with the
  tall bar already above the viewport. This is a controlled enlarged-text fixture
  and reflow check, not a claim of native browser/OS zoom certification.
- Young Explorers opens Madison without the prototype overlay. Original notebook
  behavior remains covered by isolated tests; existing notes were not inspected,
  changed, relabeled, migrated or transmitted. Temporary viewport overrides are
  reset; the enlarged-text QA tab/server are closed.

Screenshots and measured rectangles remain outside Git. This is sampled behavior,
not assistive-technology certification, all-browser coverage, every tour, native
download/print acceptance or checkpoint 24 rendered acceptance. Exact map geometry
restoration is verified at a fixed viewport; a resized viewport may reframe it.
Future runtime/content integrations require fresh browser acceptance of the bridge.

### Stage and next checkpoint

UI-1.6 implementation, local/browser QA and immutable-source rehearsals are complete;
the reading-navigation prototype is usable. The draft PR records the checkpoint and
CI results. Stop for design review. Remaining milestones are UI acceptance,
deliberate selection of a completed content snapshot, a new combined integration
checkpoint and separately authorized release/live readback. Editorial work stays
independent. Provisional next active work: 30–60 minutes for a bounded UI revision
or 45–90 minutes for selected-source integration, excluding waits; no editorial or
publication completion ETA is asserted.


## UI-1.8 — phone map navigation (November 27, 2026)

### Scope and behavior

The user authorized a phone map prototype with persistent selected-town/reading
controls and clearer county/statewide navigation. UI-1.7 is preserved at
`b411785d8381a0849c51d731845b698702d903b0`. Main was read again and remains
`8b5597b728731cd6df4ee470caaedbe7041e1ffb`. Editorial work continues independently;
no published asset, baseline, checkpoint pin, PR #5 record or private authority changes.

A wrapper groups the original map-area controls, town stepper and live status.
At 600px and below it sticks within the map panel while browsing. The town name,
Read story action and previous/next buttons remain available during map use.
The duplicate county line is omitted visually on phones; the map-area action
still identifies the county. The index keeps the group static. The same single
stepper moves into reading and returns to this wrapper on exit. No cloned control,
new button, new ID, separate selection state or map event handler is added.

The original county/statewide handlers keep their filter, zoom and pan semantics.
Labels now identify Zoom to [county], Reset [county], Show all New Jersey or Reset
statewide map as appropriate. Their accessible names match the visible wording;
original pressed/disabled states remain intact. An observer updates only these
labels after the runtime renders, with equality guards to settle its own mutations.
The source's county-label convention is guarded so future copy drift fails for
reconciliation. All five map-bar controls have at least 44px targets.

If the bar exceeds 220px or one-third of the viewport height, it scrolls normally.
Resize observation supplies map scroll clearance; source Show on map clears the
bar. Desktop controls remain in normal flow. Print hides the new grouping,
retaining the original control-hiding behavior. Return/Escape from the map's
reading action now restores focus to that original action, alongside the existing
page and map-viewport restoration. Search/index origin focus retains UI-1.7 logic.

The builder guards scope controls, ordering, their label convention and the live
status remaining inside the map panel. It moves exact original markup and rejects
an upstream status move that would accidentally wrap unrelated page content.
The existing exact-extension recovery contract remains: removing only the approved
extension recovers all four original scripts byte-for-byte. Original styles,
metadata/CSP, 186 IDs and six unaffected assets remain exact. There are still three
prototype IDs and nine files relative to main. No schema, dependency, storage,
network, analytics, history interception, hosting or publication change.

### Reproduction identities

| Component | SHA-256 |
| --- | --- |
| Builder | `ca1ccf974fbb06f38bc6855ed8da411fcb52516b1228c972e56a3078a4371b69` |
| CSS overlay | `d3e95134875b62ae51f7be0300fc0c649c2f98a916f91539113e7f05e2d52af4` |
| Navigation adapter | `2fdf89043c1540703c26b5b50398fe6fded4ab96c8e33176df6fcf7634aeccce` |
| Checkpoint 23 Primary, still pinned | `89889228a33fbef237375522ffe4911346ed91a3e48bf1775bf84c24a5ae575b` |
| Main-base Primary rehearsal | `7dfbeed1f723a3f0085056d2a6f3adde2ffba55ed149f82851acd2f3d5dc1faa` |
| Checkpoint 24 Primary rehearsal | `5a53424a5261e23b64e289684b2fcdf6c75483587c1463d4ee3764151ed3d9f5` |

### Validation and observed results

All 28 Python tests and 40 actual-adapter assertions pass. New checks cover control
grouping, upstream label/status drift, scope-label updates, preserved pressed state,
map-action return focus, measured clearance and tall/short-screen fallbacks. The
adapter harness uses invented values and no browser storage/network. Each final
composition passes its selected source's own project/script check, 16 fake-storage
notebook assertions and corpus checks (5,941 for checkpoints 23/24; 5,921 for main).
Required unchanged publishing-source checks pass; existing publication holds remain.

Sampled checkpoint-23 browser checks:

- At 320, 390, 600, 601, 768, 900, 1280 and 1600px there is no horizontal overflow,
  one stepper and five map controls with dimensions at least 44px. The bar sticks
  at the sampled phone widths and stays static above 600px. At 390x320 it becomes
  static instead of covering the map. Sampled normal-height phone bars are about
  161–203px depending on width and selected-town wrapping.
- Search for Cinnaminson, Enter its result, then Show on map returns to the map,
  focuses the original map-view control and places the canvas below the bar
  (map top about 186px; bar bottom about 176px at 390px).
- Burlington + Township + Indigenous origin retains the original two-town pool.
  After native zoom/pan, a coordinate click opens Cinnaminson from the visible
  map action. A forward step reaches Shamong. Return restores exact page Y=2029,
  the same fixed municipality's SVG geometry, all filters and focus to the map
  story action; the bar remains at Y=8. Locator clicks were excluded from entry
  coordinate comparisons because automation can scroll a target before clicking.
- County reset recovers the fitted map; statewide reset clears county scope and
  retains query/origin. Labels follow those changes without changing handlers.
  The index makes the group static; Enter from an index result and Escape retain
  index view and restore focus to its current original result link.
- Timeline T1582 and origin-citation return focus remain about 160px from the top,
  clear of the reading toolbar's 137px bottom. Light/dark phone maps were inspected.
  A fresh older-event URL opens T1582 in reading view. Young Explorers opens
  Madison without the overlay; existing browser notes were not inspected.

Screenshots and measured return/reflow evidence remain outside Git in the existing
local review directory. This is sampled browser QA, not native zoom, assistive
technology, every-tour/all-history, print/download or checkpoint-24 rendered
acceptance. Future content/runtime integration still needs fresh browser acceptance
of the original viewport bridge. Original notebook semantics remain covered with
fake storage; existing browser notes are never inspected or changed here.

### Stage and remaining milestones

UI-1.8 implementation, local/browser QA and immutable-source rehearsals are complete;
the phone map prototype is usable for design review. Save it in draft PR #7 and
stop at this checkpoint. Remaining milestones: design acceptance, deliberate
selection of a completed editorial snapshot, a new combined integration checkpoint
and separately authorized release/live readback. Editorial work continues on its
own path. Provisional next active work: 30–60 minutes for a bounded UI revision or
45–90 minutes for selected-source integration, excluding waits. No editorial or
publication completion ETA is asserted.

## Checkpoint UI-1.9 — hover previews outside the map

Stage: implementation/local QA complete; draft PR #7 records CI and review.
The large preview formerly covered northern towns. The builder now moves the
same `atlas-map-hover` element into ordinary flow directly below the map canvas,
before its caption. A quiet idle hint occupies that area when no town is pointed
at. Preview text, qualifications, relationship cues and original pointer handlers
are retained. Nothing is copied into another story or selected-town state.

The preview has static positioning and cannot overlap the SVG. Its content grows
below the map, so switching towns does not change the canvas position/height.
Devices reporting no hover and printed pages omit this pointer-only area. The
original town selection and touch/search/index/reading controls remain available.
There is no new JavaScript or observer; UI-1.8 navigation bytes are unchanged.
The new source-location guard rejects an upstream move of the preview instead of
silently relocating an unrelated region. All original IDs/scripts/styles/data and
metadata retain the existing preservation contract; only the approved UI adapter
extends the original script container, exactly as before this checkpoint.

Validation:

- 29 Python tests and 40 original-adapter assertions pass. The new negative test
  rejects upstream preview relocation. Each composition passes its own selected
  checkpoint's project/script check, 16 invented-storage notebook assertions and
  corpus guards: 5,941 for checkpoints 23/24 and 5,921 for main.
- Native pointer entry into Montague and Wantage (context click followed by menu
  dismissal) shows each full original preview outside the canvas while Lafayette
  remains selected. Preview/SVG rectangles do not intersect. With fonts settled,
  the canvas document-top stays 673.4765625px and its height stays 677px across
  those two previews; no town shifts under the pointer.
- Native click selects Wantage; zoom/pan and reading/return remain usable. At
  390x844, there is no horizontal overflow and all 564 municipality paths remain;
  the preview stays outside the canvas. Dark appearance and reading-view hiding
  were checked. No console errors were observed. Touch-device hover media,
  print, assistive technology and every source/history path are not certified by
  these sampled checks. Original scripts and Young bytes remain exact.
- The frozen content pin remains checkpoint 23. Publishing files, baselines and
  the editorial path are untouched. Main remains
  `8b5597b728731cd6df4ee470caaedbe7041e1ffb` at this checkpoint's readback.

| Identity | SHA-256 |
| --- | --- |
| Builder | `1fe42125fe427429f86bd338559cbaada60c2a141332344b59f6246b45acbb2e` |
| CSS | `bb506c09457e321e45c2c50cde73ddf185342b822171e1c1db7307650c795b39` |
| Navigation, unchanged | `2fdf89043c1540703c26b5b50398fe6fded4ab96c8e33176df6fcf7634aeccce` |
| Checkpoint 23 Primary | `06e9d817678baeab95c1f051437533bb5bfb130937635a43591463d8c257147b` |
| Main-source Primary rehearsal | `5e002d2c33b0bd163bc5bf64c033a9f93cba4301936bfa23be4f729fae24334a` |
| Checkpoint 24 Primary rehearsal | `459c2f5636daeecd176494ac9fab8e596f8d31588e3258b5e1c5aae0e298673c` |

Screenshots stay outside Git in `name-atlas-primary-review/ui-1.9-hover.png`.
Carry the accepted UI-only change into the independent performance prototype in
PR #8 and recheck composition, without advancing PERF-2 or any editorial pin.
Stop after this bounded fix is recorded. Remaining stages are design review,
PERF-2 and deliberate selected-editorial integration, then separately authorized
release/live readback. Provisional next work: 30–60 active minutes for another
bounded UI adjustment, 2–4 hours for PERF-2, or 45–90 minutes for selected-source
integration after inputs are ready; exclude waits. The existing publication
standard and open editorial release gate remain unchanged.

## Checkpoint UI-1.10 — visible desktop map previews

Stage: bounded implementation and local QA complete; draft PR #7 records CI.
UI-1.9 kept geography clear, but its preview below the tall map could fall outside
the viewport. On desktops wider than 900px that report hover, the same original
preview now temporarily occupies the selected-town card's column. Each card
sticks independently within that column, so a second card cannot push a southern
preview out of view. Moving off the map restores the selected-town card. Hover
does not change the selected town, route, filters, story or map viewport.

The wrapper is presentational. Narrow layouts and reading use display:contents,
retaining the selected story's phone/reading position. Narrow pointer layouts
keep a separate preview after the map; they do not receive the desktop visibility
guarantee. Devices reporting no hover and print omit the preview. Print explicitly
resets desktop stickiness. Keyboard-visible focus anywhere in the atlas, or focus
inside the selected story, keeps that story available instead of substituting the
hover card. Index and reading modes also retain the original selected story.
The hidden selected card keeps its exact measured width. The combined renderer
check caught that display:none changed it to zero, triggering the original size
observer and dismissing the preview. Absolute placement with visibility:hidden
removes that card from flow and interaction while preserving its width; no
observer or runtime patch is needed. Desktop width stays 538.203125px before,
during and after sampled hover transitions. The preview remains visible across
successive observations after the original size observer has settled.

This changes bounded markup and CSS only. There is no additional JavaScript,
observer, listener, stored selection, dependency or content copy. The original
preview node and complete text are moved once by the builder. Original runtime,
data, styles, metadata/CSP, IDs and the six assets outside Primary retain their
existing preservation contract; the approved UI-1.8 adapter bytes are unchanged.

Validation:

- 29 Python tests and 40 actual-adapter assertions pass. Compositions against
  checkpoints 23/24 and main pass their selected source's project/script checks,
  16 fake-storage notebook assertions and corpus guards (5,941 for each editorial
  snapshot; 5,921 for main). Publishing files, baselines and the content pin stay
  unchanged. Live main readback remains
  `8b5597b728731cd6df4ee470caaedbe7041e1ffb`.
- Native Montague/Wantage pointer entry leaves Lafayette selected at #town=1913.
  With fonts settled, map document-top is 672.4765625px and height is 679px across
  those previews. Their rectangles never intersect the map. Pointer exit restores
  Lafayette; native click selects Wantage. Tab restores the selected panel and
  focuses the original zoom control. Reading/return, index/map, zoom/native pan
  and reset remain usable. Light/dark appearances were checked; no console errors
  were sampled. No browser notes were inspected or changed.
- Lower Township's southern preview at 960x500 is fully visible from y=16 to
  241.890625px while the map remains separate. At 390x844, selected story, legend
  and map retain their sequence; width is 390px with no horizontal overflow, all
  564 paths remain, and the pointer preview is below the map. Native touch media,
  enlarged text, assistive technology, print, every history/source path and
  checkpoint-24 rendered acceptance are not certified by these sampled checks.

| Identity | SHA-256 |
| --- | --- |
| Builder | `7b4e9b77d4e0a97b7ac7cf1839767a752a3201a98ef3676725968413fd228a2d` |
| CSS | `aba79477f56ef31a3abe6ddfc4283083937a9cfef95bc126af28b412ccb3aefa` |
| Navigation, unchanged | `2fdf89043c1540703c26b5b50398fe6fded4ab96c8e33176df6fcf7634aeccce` |
| Checkpoint 23 Primary | `b5de5d741ffab0977e522ba04e17b7dba4ecfe363a7698574339b4f440264583` |
| Main-source Primary rehearsal | `f4d1e3800a2aad0be22fecd5bb1660bc39a4b55de8a108306e6f9dba9421ad48` |
| Checkpoint 24 Primary rehearsal | `7edb69823d00f8262a9471944eb00441de7b38dd9bc865d8ba5686d217e1b3b5` |

Screenshot: `name-atlas-primary-review/ui-1.10-hover.png`, outside Git. Carry this
UI-only checkpoint into PR #8 and verify composition without advancing PERF-2.
Stop after this bounded refinement is recorded. Remaining milestones are design
acceptance, PERF-2, deliberate selection of a completed editorial snapshot and
combined acceptance, then separately authorized release/live readback. Provisional
active work: 30–60 minutes for another bounded UI revision, 2–4 hours for PERF-2,
or 45–90 minutes for selected-source integration after inputs are ready; exclude
waits. Editorial progress and the existing open publication gate remain separate.
