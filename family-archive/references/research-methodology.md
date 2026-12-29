# Research Methodology & Integrity

## 1. Non-Leading Intake Interview (Blank Tree)

Ask only the smallest set of questions needed to start the first targeted search:
1. Who is the earliest ancestor on the branch you want to trace first (full name, birth/death year or range, town)?
2. Do you know their spouse, parents, or **siblings**? *(Siblings often left better immigration, naturalization, or tombstone records.)*
3. What family documents, photos, gravestones, or exports (GEDCOM, RTF, PDF chart) already exist?
4. Are there family stories or name-change rumors to test? *(Record as `[REPORTED]`, never `[PROVEN]`.)*
5. Which living relatives should be masked if the archive is ever shared?

---

## 2. Two-Detail Identity Resolution Rule

Never merge two records on a shared name (or name + rough birth year) alone. Before linking two records as the same person, require **at least two meaningful corroborating details beyond the name**, independently supported where possible:

- Exact or narrow birth date (especially day + month)
- Exact village/town, parish, or street/house number (*Hausnummer*)
- Named parents (including mother's maiden name or patronymic)
- Named spouse or matching sibling cluster
- Occupation, trade, or military unit
- Stable archival identifier (passport #, act #, grave plot/row, Page of Testimony ID)
- Original signature or verified photograph

If a link only has 1 detail or a surname match: keep it as a **quarantined candidate node** (`[MODERATE]` or `[SPECULATIVE]`) with an explicit "next test to prove/disprove."

---

## 3. Separating Observation Layers

For every primary scan or document, record four distinct layers:
1. **Image & Locator:** Archive, Fond / Opis / Delo (or Film / DGS), image/folio/act/household #, URL, date inspected.
2. **Literal Transcription:** Copy the exact text in the original script (Cyrillic, Polish, German, Hungarian, Hebrew, Yiddish) without "correcting" spelling.
3. **Translation:** Translate faithfully; mark illegible characters as `[?]` and uncertain readings as `[reading?]`.
4. **Interpretation:** Note what the record supports, what conflicts with prior claims, and what it does **not** prove (e.g., a formal transport order does not prove arrival or death).

**Hypothesis-blind check:** For decisive ambiguous handwriting or a single-document parent link, re-read the cropped image without assuming the expected name. Compare letter shapes against known letters on the same page by the same clerk.

---

## 4. Positive Controls & Negative Searches

Before logging "not found in Archive X":
1. **Test a known-positive control** in the same collection/index (e.g., a neighbor, a known surname in that town, or an already-confirmed relative) to prove your search syntax, script, and filters work.
2. Record **exact query string, spelling variants, filters, date range, and pages actually read** (not just catalog counts).
3. Distinguish:
   - **`NEGATIVE (searched)`** — Verified pages inspected; person genuinely absent within stated scope.
   - **`BLOCKED`** — Cloudflare/Incapsula WAF, login wall, fee, or outage prevented access. Log the exact URL for manual browser review.
   - **`PARTIAL`** — Index checked, original images not yet viewed.

---

## 5. Five-Angle Rule Before Declaring a Dead End

Before calling a line a dead end, try at least **five materially different avenues** where accessible:
1. **Different record creator:** Civil register vs. religious/rabbinic book vs. tax/revision list vs. cemetery/burial card.
2. **Collateral relatives:** Siblings' US/UK/Israeli naturalizations, marriage acts, or Holocaust Pages of Testimony (inspect the **Submitter**!).
3. **Historical jurisdiction & neighbors:** Adjacent district/uezd, province changes, or neighboring villages where couples registered marriages.
4. **Address / house number / directory:** Cadastral maps (*Hausnummer*), business/telephone directories, newspapers, and reverse-address searches.
5. **Postwar & military tracing:** Arolsen Archives, Yad Vashem evacuation lists, WWI/WWII military casualties, restitution/compensation files, Yizkor books.

---

## 6. Conflict Ledger Format

Never silently overwrite conflicting dates, spellings, or relationships. Assign each conflict a stable ID (`C1`, `C2`, ...):

| ID | Person / Claim | Value A (Source) | Value B (Source) | Resolution / Next Test |
| :--- | :--- | :--- | :--- | :--- |
| `C1` | Example: Aron K. death date | Dec 18, 1979 (ancestor book) | Nov 1979 (secondary index) | Inspect Haifa Chevra Kadisha grave card (Plot/Row/Grave) & Hebrew date |

---

## 7. Primary Scan Naming Convention

Use a consistent, sortable filename so scans stay self-documenting across folders and websites:

```text
YYYY[-MM-DD]_Town_Archive-Fond-Opis-Delo_Scan-NNN[_fFolio]_HH-NN_Role_Names.png
```

Examples:
- `1850_Adutiskis_LVIA-515-15-898_Scan-875_f442v_HH53-Male_Given-Patronymic-Surname.png`
- `1834_Adutiskis_LVIA-515-15-635_Scan-435_f244_HH71-Female_Wife-Name.png`
- `1936_Zamosc_APZ-Act-30_Marriage_Bride-Groom.jpg`

Keep **full-page scans** untouched and save **tight zooms/letter comparisons** alongside them (e.g., `..._patronymic_zoom.png`).

---

## 8. Access Control & Archive Outreach Etiquette

- Never script around Incapsula, Cloudflare, CAPTCHAs, or paywalls.
- Stop immediately on HTTP 403 / WAF block / login requirement and give the user the exact URL and action needed.
- Never submit external archive emails, forms, or FOIA requests without explicit user approval. When drafting an inquiry, write it in **both the archive's working language** (Lithuanian, Polish, Ukrainian, Russian, Hungarian, Romanian, German, Hebrew) **and English**, omitting private details of living people.
