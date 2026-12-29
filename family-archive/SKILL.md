---
name: family-archive
description: >-
  Evidence-first genealogy research and interactive family-archive website
  builder. Use when researching ancestors across historical borders (especially
  Ashkenazi, Litvak, Polish, Ukrainian, Galician, Romanian, Hungarian, Austrian,
  French, Holocaust, and diaspora records), verifying primary archival scans,
  resolving identity conflicts, maintaining a GEDCOM/JSON tree, or building a
  portable React/Vite family tree website with fan chart, pedigree DAG, map,
  timeline, evidence log, Y-DNA line view, and single-file offline HTML export.
---

# Family Archive — Research & Website Skill

Build a **reproducible, evidence-first family archive** and turn it into an **interactive, portable website** you can share with relatives—even as a single offline HTML file.

## Golden Rules

1. **Never fabricate or silently merge.** Every relationship claim gets a confidence tier: `[PROVEN]`, `[STRONG]`, `[MODERATE]`, or `[SPECULATIVE]`. Quarantine candidate ancestors separately from proven nodes until primary evidence connects them.
2. **Protect living people.** Never run public searches for living individuals, and mask living people's private details (exact birth dates, addresses, emails, restricted documents) in public outputs, archives, and exported websites.
3. **Require two corroborating details beyond a name** before asserting two records describe the same person (e.g., exact date/place, parents, spouse, address, house number, witness, or stable archive ID).
4. **Separate image, transcription, translation, and interpretation.** Keep raw scans intact and record exact repository locators (`Archive / Fond / Opis / Delo / Image / Household / Act`).
5. **Respect access controls.** Never bypass Cloudflare/Incapsula WAFs, CAPTCHAs, login walls, or paywalls. Stop at the first block, log the exact URL and requirement, and hand the user a targeted browser checklist.
6. **Leave a clean handoff.** Track negative queries, conflicts, and exact next URLs in `RESEARCH_LOG.md` and `NEXT_CHAT_HANDOFF.md` so future sessions never repeat dead-end searches.

---

## Mode Router

Choose the workflow matching the user's request:

- **Starting a new family tree or processing uploaded records?** → Follow **Phase 1: Intake & Research Loop** below, and read [research-methodology.md](references/research-methodology.md).
- **Researching Jewish / Ashkenazi / Eastern & Central European lines?** → Read [ashkenazi-and-regional.md](references/ashkenazi-and-regional.md) and run `scripts/kinnui_dm_helper.py` to expand name variants and Daitch-Mokotoff Soundex codes.
- **Looking for the right archives, portals, or film numbers?** → Read [archive-directory.md](references/archive-directory.md).
- **Structuring, auditing, or exporting tree data (JSON / GEDCOM 5.5.1)?** → Read [data-contract.md](references/data-contract.md) and run `scripts/validate_tree.py`.
- **Building or upgrading the interactive family tree website?** → Read [website-blueprint.md](references/website-blueprint.md) (or grab the copy-paste prompt in [website-starter-prompt.md](references/website-starter-prompt.md)).

---

## Phase 1: Intake & Research Loop

Copy this checklist to track progress:

```text
Research Progress:
- [ ] 1. Run concise intake & preserve baseline artifacts
- [ ] 2. Expand name variants, scripts, and historical place names
- [ ] 3. Check archival survival & select primary portals
- [ ] 4. Execute searches, inspect original images, and log negatives
- [ ] 5. Apply two-detail identity test & quarantine ambiguous leads
- [ ] 6. Update canonical JSON/GEDCOM, RESEARCH_LOG.md & validate
- [ ] 7. Write NEXT_CHAT_HANDOFF.md for the next session
```

1. **Intake & baseline.** Ask only for missing facts that discriminate the next search (focal ancestor, approximate dates, town/district, known spouse/parents, family stories attributed as `[REPORTED]`). Preserve existing IDs and baseline files.
2. **Expand names & places.** Map every person across: sacred/Hebrew name (*Shem HaKodesh*), Yiddish *kinnui*, civil/imperial name (Russian, Polish, German, Hungarian, Romanian, French), and diaspora English name. Resolve historical vs. modern borders (e.g., Vilna Gub. → Lithuania/Belarus/interwar Poland; Banat/Transylvania → pre-WWI Hungary vs. modern Romania; Galicia → Austria-Hungary vs. Poland/Ukraine).
3. **Select primary archives.** Use [archive-directory.md](references/archive-directory.md). Prefer **original record images** over indexes, and independent record creators over copies of the same index.
4. **Search & log.** Before calling a collection a "negative," verify a **known-positive control** in the same collection to confirm your query format works. Log actual pages/frames inspected, exact query strings, filters, and blocked URLs.
5. **Resolve identities.** Record conflicting dates/names side-by-side instead of silently overwriting. If a single-document parent link or ambiguous handwriting is decisive, seek an independent reading of the raw image before promoting it. Try **at least five materially different angles** (alternate record creator, sibling emigration/naturalization, street/house number, historical jurisdiction, postwar tracing/cemetery) before calling a dead end.
6. **Validate & save.** Update `familyTree.json` and `katzir_tree.ged` (or `<family>_tree.ged`) following [data-contract.md](references/data-contract.md), then validate:
   ```bash
   python3 scripts/validate_tree.py path/to/familyTree.json
   ```
7. **Handoff.** Use [handoff_template.md](examples/handoff_template.md) to record proven depth, quarantined leads, conflict IDs, exact portal URLs, and ready-to-paste next-step prompts.

---

## Confidence Tiers

| Tag | Meaning | Safe to merge into proven pedigree? |
| :--- | :--- | :--- |
| `[PROVEN]` | Primary record image(s) or multiple independent authoritative records directly state the link with conflicts resolved | Yes |
| `[STRONG]` | High-specificity match (2+ corroborating details beyond name) across credible records; minor gap remains | Yes (show badge & rationale) |
| `[MODERATE]` | Plausible candidate with partial overlap; needs primary image verification | **No** — keep as candidate node |
| `[SPECULATIVE]` | Hypothesis, family rumor, or single-detail name match | **No** — quarantine strictly |

Always evaluate the **specific claim** (e.g., parentage vs. exact death date vs. town of birth), not an entire person. A confirmed identity does not prove every event attached to that person.

---

## Phase 2: Build the Archival Website

Follow [website-blueprint.md](references/website-blueprint.md) to scaffold a clean **React 19 + Vite** web app backed by a single canonical `familyTree.json` dataset. Core design principles:

- **Warm archival aesthetic:** Parchment canvas (`#f5f2ea`), crisp serif titles, calm branch-tinted colors, and distinct color-coded confidence pills.
- **10 complementary views:** Fan Chart, Pedigree Graph (DAG with pedigree-collapse deduplication), Map & Migration Route, Family Book (narrative), Artifacts & Scans Gallery, Timeline & Places, Evidence Log (conflicts + sources), Research Updates, Paternal Y-DNA Line, plus a universal Person Detail Drawer and `⌘K` Filter Bar.
- **Bilingual-ready:** Support optional LTR/RTL switching (e.g., EN + Hebrew `עב`) from day one with `dir={isRtl ? 'rtl' : 'ltr'}`.
- **Portable & offline:** Bundle the built single JS + CSS into one standalone `<Family> Archive.html` via `scripts/build-offline.mjs` so relatives can double-click it offline with no server.
- **Two-way data portability:** Include one-click **GEDCOM 5.5.1** and **JSON** downloads that preserve citations and respect living-person privacy flags.

---

## Bundled Scripts

Both scripts use **Python 3 standard library only** (zero installs required):

- **`scripts/validate_tree.py`** — Checks `familyTree.json` for broken IDs, parent/child cycles, impossible chronology (e.g., child born before parent or after parent's death window), invalid confidence tiers, missing conflict/source references, and living-person privacy exposure.
  ```bash
  python3 scripts/validate_tree.py examples/fictional_tree.json
  ```
- **`scripts/kinnui_dm_helper.py`** — Generates 6-digit multi-branch Daitch-Mokotoff Soundex codes, expands Ashkenazi *Shem HaKodesh* ↔ *Kinnui* ↔ Civil ↔ English equivalents, and flags Deceased-Grandparent Naming Rule conflicts.
  ```bash
  python3 scripts/kinnui_dm_helper.py --given "Hershel" --surname "Kuritzky" --grandparent "Zvi"
  ```

---

## References & Templates

- [research-methodology.md](references/research-methodology.md) — Intake interview, two-detail identity test, conflict ledger, positive controls, scan naming
- [ashkenazi-and-regional.md](references/ashkenazi-and-regional.md) — 4-layer naming, Revision Lists (1795–1858), 7-region archive router, Hungary/Romania/Galicia/Pale rules, anti-myth firewalls
- [archive-directory.md](references/archive-directory.md) — Curated URLs across Eastern/Central/Western Europe, US, Israel, Holocaust, military & historical press
- [data-contract.md](references/data-contract.md) — `familyTree.json` schema, GEDCOM 5.5.1 rules, privacy masking, primary scan naming
- [website-blueprint.md](references/website-blueprint.md) — Full React 19 + Vite architecture, 10 views, design tokens, i18n RTL, single-file offline HTML bundler
- [website-starter-prompt.md](references/website-starter-prompt.md) — Ready-to-paste prompt to build the website in one shot
- [examples/fictional_tree.json](examples/fictional_tree.json) — Fictional sample tree demonstrating schema, pedigree collapse, conflict, and quarantined lead
- [examples/handoff_template.md](examples/handoff_template.md) — Multi-session research handoff template
