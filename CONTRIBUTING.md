# Working on the atlas

Start with [the current state](project/CURRENT_STATE.md). Use a branch and a pull
request for every change. The owner can merge their own PR after the required
checks pass; a second person's review is encouraged when available.

Run `python3 scripts/check_project.py` and
`python3 -m unittest discover -s tests -v` and `node tests/notebook.mjs` and `node tests/corpus.mjs` from the repository root. Python 3.10+
and Node.js 22+ are sufficient; there is nothing to install from npm or pip.
Run `python3 scripts/audit_public_copy.py --strict` to inspect process-language candidates in every shipped data store. The remediation branch intentionally blocks CI while candidates remain. A scanner pass is **not** publication clearance: complete the required contextual and human review for all 564 municipalities in each edition. See [the publication standard](project/PUBLICATION_STANDARD.md), [open remediation register](project/PUBLIC_COPY_REMEDIATION.md) and [structural checkpoint](project/PUBLIC_COPY_CHECKPOINT_1.md).

Run `python3 scripts/preview.py` for a loopback preview at
`http://127.0.0.1:8780/nj-name-atlas/`. The preview serves only website files.

The automated checks protect the exact publishing asset list, reviewed bytes,
564-profile narrative coverage and guarded categories, authoritative data identities, embedded-resource
policy, edition links and JavaScript syntax. Negative tests prove corruption and
accidental private-file additions are rejected. These checks supplement browser
review; they do not certify historical truth, all devices or native downloads.

For every research, narrative, category, public copy or UI change, apply the three-layer separation in project/PUBLICATION_STANDARD.md. Retain original wording, research-process notes and file/source-access metadata in the private authority; export only reviewed reader fields and public citations. A hidden panel, raw JavaScript object or compressed HTML/JSON payload is still public exposure. Do not conflate a historically uncertain origin with a source not yet inspected. The checklists in .github/PULL_REQUEST_TEMPLATE.md and the remediation register must be completed before declaring a copy release clean.

For an atlas-content change, first obtain its factual authority from the private
research repository. Preserve raw wording and uncertainty; distinguish a date's
reported form from a chosen normalization. Save exact before/after mappings and
source references. Update approved asset identities only after that review.
Never upload source workbooks or internal audit material to demonstrate a PR.

For UI changes, inspect both editions, a current and older record, town/event deep
links, phone layout, keyboard focus and source/lesson controls. Use invented notes
only, and do not inspect or overwrite existing notes. Record what was actually
tested and what remains uncertain. Check the real Pages address after deployment.

Report bugs with the issue forms. For historical corrections provide public source
links, quoted wording and the uncertainty; a proposed correction is not a fact.
Do not file new issues or send messages automatically on someone else's behalf.

Checkpoint handoffs must include the general progress tracker and active-work ETA,
with research coverage separated from website and release work. Stop at checkpoints.

The production pages now compose the current reviewed editorial snapshot with the shared design adapters. Before editing generated assets, read project/production-build.json and project/combined-release-evidence.json. Run `python3 scripts/check_design_build.py` to verify all seven output identities. Prototype negative tests load the pinned pre-design Git blobs; production checks still inspect the actual shipped pages. Quality CI fetches only that immutable source for reproduction. Keep the copy/content baselines and correction maps exact; a reviewed presentation change may update only its asset identities and evidence.

The Hanover source-title draft adds a separate, hash-bound correction layer after
design composition. Read [its evidence](project/SOURCE_TITLE_CORRECTION.md) before
changing it. `python3 scripts/build_production.py --output-dir /new/outside/git/path`
reproduces all seven current draft assets. The original copy baseline and 14,681
proposals remain exact. `production-copy-baseline.json` supplies only four current
identity hashes per edition; it cannot override reader, authority or category
semantics. The accepted Primary design hash is checked before correction, and
the complete corrected output is checked separately. Never patch generated pages
without reproducing them and recording the semantic and asset evidence first.

Owner-approved reader edits, including complete town batches, use a separate manifest and the same
stale-field correction mechanism. Read
[the reader-copy correction contract](project/READER_COPY_CORRECTIONS.md) before
changing it. Rebuild the complete output and derive its identities automatically;
do not rewrite frozen historical/copy baselines to accept a new reader string.

The [Dennis Township batch](project/DENNIS_READER_COPY.md) records the first
complete-town flow edit and the protected sidebar field scope. Keep individual
field mappings and complete payload identities even when the owner approves a
coherent batch.
