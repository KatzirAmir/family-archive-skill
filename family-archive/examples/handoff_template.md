# Next Chat Handoff — [Family Name] Family Tree Research

Use this document to resume genealogy research in a new chat without losing context, repeating negative queries, or merging speculative leads into proven lines.

---

## 1. Ready-to-Paste Context Block

> We are continuing archival genealogy research on the **[Family Name] Family Tree** for proband **[Name]**. Canonical data lives in `app/src/data/familyTree.json` and `app/src/data/<family>_tree.ged`.
>
> **Current Proven Depth & Key Anchors:**
> - **Paternal Y-Line ([Surname]):** Proven to **[Ancestor]** (Gen N, est. b. ~YYYY) in **[Town, Historical Region]**. Pre-YYYY candidates are quarantined as `[SPECULATIVE]`.
> - **Branch 2 ([Surnames]):** Proven to **[Ancestor]** via `[Source / Act #]`.
> - **Branch 3 ([Surnames]):** ...
>
> **Strict Rules:** (1) Never search or expose living individuals; (2) Tag every claim `[PROVEN]`, `[STRONG]`, `[MODERATE]`, or `[SPECULATIVE]`; (3) Never link candidate households without 2+ corroborating details beyond the name; (4) Do not re-run queries already logged as negative in `RESEARCH_LOG.md`.

---

## 2. Exact Archive URLs & Access Status

| Portal / Collection | Exact URL | Access Status | Target Branch & Use |
| :--- | :--- | :--- | :--- |
| **Example Portal 1** | `https://...` | `OK` / `CLOUDFLARE 403` / `LOGIN` | Exact fond/opis/delo, film/DGS, or town target |

---

## 3. Open Conflicts

| ID | Person | Conflict | Next Test |
| :--- | :--- | :--- | :--- |
| `C1` | [Name] | [Date/Place A vs. B] | [Primary record to inspect] |

---

## 4. Quarantined Leads (`[MODERATE]` / `[SPECULATIVE]`)

- **[Candidate Name]** (proposed link to `[ID]`) — Why quarantined & exact next test.

---

## 5. Ready-to-Paste Next-Step Prompt

> Using `RESEARCH_LOG.md` and `NEXT_CHAT_HANDOFF.md`, focus on: (1) [specific primary record or conflict]; (2) [specific portal + spelling variants / DM Soundex]; (3) [update `familyTree.json`, run `validate_tree.py`, and log negative results with positive controls].
