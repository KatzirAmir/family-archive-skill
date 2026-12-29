# Copy-Paste Prompt: Build My Family Archive Website

Give this prompt to your coding agent (Antigravity, Claude Code, Codex, Cursor) along with your `familyTree.json`, GEDCOM, or ancestor list RTF/PDF:

---

> Build me an interactive, archival-style family tree website in **React 19 + Vite + `lucide-react`**, using the `family-archive` skill's `references/website-blueprint.md` and `references/data-contract.md`.
>
> **Requirements:**
> 1. **Parse my input** (`[ATTACH YOUR GEDCOM / RTF / JSON HERE]`) into a canonical `app/src/data/familyTree.json` matching the data contract, preserving all dates, historical places, sources, conflicts, and confidence tiers (`proven`, `strong`, `moderate`, `speculative`). Quarantine unverified candidates separately. **Mask living people's private details** (`isLiving: true`).
> 2. **Validate the data** with `python3 scripts/validate_tree.py app/src/data/familyTree.json` before building the UI.
> 3. **Warm archival parchment design:** `#f5f2ea` canvas, `#fbf9f3` surface, serif headings, calm branch color palette, and color-coded confidence badges.
> 4. **Build these views:**
>    - **Fan Chart** (interactive concentric SVG Ahnentafel chart; click to open Detail Drawer, button to refocus any ancestor as root)
>    - **Pedigree Graph** (DAG layout with pedigree-collapse deduplication badges)
>    - **Map & Migration Route** (historical towns & family routes)
>    - **Family Book** (readable generational narrative with inline citations)
>    - **Artifacts Gallery** (searchable cards for primary scans, photos, and documents)
>    - **Timeline & Places** explorer
>    - **Evidence Log** (4-tier confidence audit + side-by-side Conflict Ledger)
>    - **Research Updates** log
>    - **Direct Paternal Y-DNA Line** tracker
>    - **Global `⌘K` FilterBar** (search name/alt-name/town, filter by branch, town, generation, confidence) + universal **Detail Drawer**
> 5. **Export & Portability:** One-click **GEDCOM 5.5.1** and **JSON** downloads, optional **EN / HE (RTL)** toggle, and a `scripts/build-offline.mjs` step in `npm run build` that outputs one standalone `<Family> Archive.html` file I can double-click offline.
> 6. **Verify:** Run `npm run build`, fix any warnings/errors, and confirm both the dev server and standalone HTML render cleanly.
