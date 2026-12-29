# Family Archive Skill

An open, evidence-first **agent skill** for researching your family history *and* building a beautiful, interactive, portable family archive website—even as a single offline HTML file you can share with relatives.

Designed to work with **any family heritage**, with deep, battle-tested specializations for **Ashkenazi, Litvak, Polish, Ukrainian, Galician, Romanian, Hungarian, Banat/Transylvanian, Austrian, French, Holocaust-era, and diaspora** research.

> **Privacy note:** This public repository contains zero real family data, scans, or personal information—only reusable workflows, curated archive directories, a website blueprint, Python helpers, and a fictional sample tree.

---

## What It Helps You Do

1. **Research rigorously** — Non-leading intake interview, two-detail identity matching, confidence tiers (`proven` / `strong` / `moderate` / `speculative`), positive controls for negative searches, conflict tracking, and quarantined leads so guesses never pollute your real tree.
2. **Navigate tough archives** — Curated portals across Lithuania, Belarus, Poland, Ukraine, Romania, Hungary, Austria, Czechia, France, the US, Israel, Holocaust registries, Soviet/WWI military archives, and historical Jewish press—plus FamilySearch film/DGS browsing tips and rate-limit/WAF etiquette.
3. **Decode names & borders** — 4-layer Ashkenazi naming (*Shem HaKodesh* ↔ *Kinnui* ↔ Civil ↔ English), 6-digit Daitch-Mokotoff Soundex, the Deceased-Grandparent Naming Rule, 10 Russian Revision Lists (1795–1858, including the 1811 males-only trap), Magyarization, and anti-myth firewalls.
4. **Verify primary scans** — Standardized scan naming (`Year_Town_Archive-Fond-Opis-Delo_Scan-N_HH_Names.png`), line-by-line transcription separation, and multi-session handoff notes so you never repeat negative queries.
5. **Build an archival website (better than a basic tree)** — Complete blueprint for a React 19 + Vite archival web app featuring:
   - Interactive **Fan Chart** (click to refocus root, click to inspect)
   - **Pedigree Graph (DAG)** with pedigree-collapse deduplication
   - **Map & Migration Route** across shifting historical borders
   - **Family Book** editorial narrative
   - **Artifacts & Primary Scans Gallery**
   - **Timeline & Places** directory
   - **Evidence Log** (4-tier confidence badges + conflict tracker)
   - **Research Updates** log
   - **Direct Paternal Y-DNA Line** view
   - **Person Detail Drawer** & `⌘K` global filter bar
   - Optional **Bilingual (LTR + Hebrew/RTL)** toggle
   - **GEDCOM 5.5.1 + JSON** dual export with living-person privacy masking
   - **Single-file offline HTML bundler** so the whole site opens in any browser with zero hosting

---

## 3 Ways to Use This Skill

### Option 1 — Install as an Agent Skill (Claude Code, Codex, Cursor, Antigravity)
Copy the `family-archive/` folder into your project or personal skills directory:
```bash
git clone https://github.com/KatzirAmir/family-archive-skill.git
# Copy family-archive/ into your tool's skills folder, e.g.:
cp -r family-archive-skill/family-archive ~/.agents/skills/
```
Then ask your agent:
> "Use the `family-archive` skill to research my family starting from this GEDCOM / ancestor list / story, and keep a research log and handoff file."

or:
> "Use the `family-archive` skill's website blueprint to build my interactive offline family archive website from `familyTree.json`."

### Option 2 — Paste into ChatGPT / Gemini / Claude (no setup)
Upload `family-archive/SKILL.md` (and any relevant file from `family-archive/references/`) along with your starting notes or GEDCOM, and paste:
> "Follow the attached `family-archive` skill. Start with what I share, ask only for missing details that matter, tag every claim `[PROVEN]`/`[STRONG]`/`[MODERATE]`/`[SPECULATIVE]`, quarantine unverified leads, and never expose living people."

### Option 3 — Jump straight to building the website
Open [`family-archive/references/website-starter-prompt.md`](family-archive/references/website-starter-prompt.md), copy the prompt, and give it to your coding agent alongside your family data.

---

## Repository Structure

```text
family-archive-skill/
├── README.md
├── LICENSE
└── family-archive/
    ├── SKILL.md                             # Main entry point (workflow + checklists)
    ├── references/
    │   ├── research-methodology.md          # Integrity, identity resolution, conflicts, handoffs
    │   ├── ashkenazi-and-regional.md        # Naming layers, DM Soundex, Revision Lists, 7 regions, traps
    │   ├── archive-directory.md             # Curated portals, APIs, FamilySearch & military archives
    │   ├── data-contract.md                 # familyTree.json schema, GEDCOM 5.5.1, privacy, scan naming
    │   ├── website-blueprint.md             # 10-view React/Vite architecture, design tokens, offline build
    │   └── website-starter-prompt.md        # Copy-paste prompt to scaffold the archive website
    ├── scripts/
    │   ├── validate_tree.py                 # Zero-dependency validator for familyTree.json
    │   └── kinnui_dm_helper.py              # Zero-dependency Daitch-Mokotoff + Kinnui name helper
    └── examples/
        ├── fictional_tree.json              # Fictional sample dataset matching data-contract.md
        └── handoff_template.md              # Multi-session research handoff template
```

## Quick Script Checks

```bash
python3 family-archive/scripts/validate_tree.py family-archive/examples/fictional_tree.json
python3 family-archive/scripts/kinnui_dm_helper.py --given "Hershel" --surname "Kuritzky" --grandparent "Zvi"
```

---

## Credits & Inspirations

Built from lessons learned while creating a full archival family-tree app and research workflow, and enriched by outstanding open-source genealogy skills:
- [anihakutin/genealogy-research-skill](https://github.com/anihakutin/genealogy-research-skill) — research integrity rules, positive-control negative searches, non-leading intake, Family Folio design thinking, and global archive pathways.
- [ItIsCuthNotCup/genealogy-agent-skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills) (`ashkenazi-pale-galicia-litvak-jewish-genealogy`) — 4-layer Ashkenazi naming, 6-digit Daitch-Mokotoff Soundex, Deceased-Grandparent rule, 10 Russian Revision Lists, anti-myth firewalls, and verified free APIs.

## License

MIT — fork it, improve it, and share it with your family!
