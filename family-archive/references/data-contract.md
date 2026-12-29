# Canonical Data Contract (`familyTree.json` & GEDCOM 5.5.1)

A single canonical `familyTree.json` drives every view in the website, exports cleanly to GEDCOM 5.5.1, and stays auditable by `scripts/validate_tree.py`.

---

## 1. Top-Level JSON Schema

```json
{
  "metadata": {
    "title": "Example Family Tree",
    "probandId": "I1",
    "generatedAt": "2026-12-28T00:00:00Z",
    "schemaVersion": "1.0.0",
    "counts": {
      "totalPeople": 0,
      "candidateNodes": 0,
      "livingPeople": 0,
      "families": 0,
      "sources": 0,
      "conflicts": 0
    },
    "branches": [
      { "id": "paternal", "label": "Paternal Line", "regions": ["Vilna", "Haifa"] }
    ],
    "confidenceTiers": ["proven", "strong", "moderate", "speculative"]
  },
  "persons": { "I1": { ... } },
  "families": { "F1": { ... } },
  "sources": { "S1": { ... } },
  "conflicts": [ { ... } ],
  "candidates": { "C_I1": { ... } }
}
```

### Person Record (`persons.<id>`)
| Field | Type | Notes |
| :--- | :--- | :--- |
| `id` | string | Stable ID (`I1`, `I2`, ...). Never reuse or renumber once assigned. |
| `ahnentafel` | int \| null | Primary Ahnentafel # relative to proband (`1`, `2`, `3`, ...). |
| `ahnentafelNumbers` | int[] | All Ahnentafel #s if person appears twice via **pedigree collapse** (e.g., `[55, 57]`). |
| `name` | string | Full display name (Latin script). |
| `hebrewName` | string? | Optional Hebrew/Yiddish script name for RTL view. |
| `altNames` | string[]? | Spelling variants, *kinnuim*, maiden names, Magyarized forms. |
| `sex` | `"M" \| "F" \| "U"` | Biological/recorded sex. |
| `generation` | int | `1` = proband, `2` = parents, `3` = grandparents, ... |
| `branch` / `branches` | string / string[] | Branch slug(s) matching `metadata.branches`. |
| `isYdnaLine` | boolean? | `true` for the direct patrilineal line (father → father's father). |
| `isLiving` | boolean | **Privacy flag.** When `true`, mask exact birth dates, addresses, and contact info in public/offline exports. |
| `confidence` | enum | `"proven" \| "strong" \| "moderate" \| "speculative"` |
| `birth` / `death` | object \| null | `{ "date": { "raw": "1884", "year": 1884, "qualifier": "ABT" \| null }, "place": { "display": "...", "town": "...", "region": "...", "country": "..." } }` |
| `parentsFamilyId` | string \| null | Points to `families.<id>`. |
| `spouseFamilyIds` | string[] | Points to `families.<id>[]`. |
| `towns` | string[] | Normalized town names used by the FilterBar & MapView. |
| `sources` | string[] | Source IDs (`["S1", "S2"]`). |
| `notes` | string? | Concise provenance note or biography. |

### Family Record (`families.<id>`)
```json
{
  "id": "F1",
  "husbandId": "I2",
  "wifeId": "I3",
  "childrenIds": ["I1"],
  "marriage": { "date": { "raw": "1932", "year": 1932 }, "place": { "display": "Vilna, Poland" } },
  "confidence": "proven",
  "sources": ["S1"]
}
```

### Source Record (`sources.<id>`)
```json
{
  "id": "S1",
  "title": "1850 Adutiskis Revision List (LVIA Fond 515)",
  "type": "primary_scan",
  "locator": "LVIA F.515, ap.15, b.898, img 875, f.442v, HH 53",
  "url": "https://eais.archyvai.lt/...",
  "accessStatus": "inspected",
  "citation": "Full bibliographic citation or archive ref."
}
```

### Conflict Record (`conflicts[]`)
```json
{
  "id": "C1",
  "personId": "I8",
  "field": "death.date",
  "values": [
    { "value": "1979-12-18", "source": "Ancestor book" },
    { "value": "1979-11", "source": "Secondary index" }
  ],
  "status": "open",
  "nextTest": "Inspect Haifa Chevra Kadisha grave card."
}
```

### Quarantined Candidates (`candidates.<id>`)
Keep unverified ancestors in `candidates` (never in `persons` with `parentsFamilyId` wired into the proven pedigree) until primary evidence clears the two-detail test. Include `"reason"`, `"proposedLinkTo"`, `"confidence"`, and `"nextTest"`.

---

## 2. GEDCOM 5.5.1 Export Rules

- Header: `0 HEAD` → `1 GEDC / 2 VERS 5.5.1` → `1 CHAR UTF-8`.
- Map `I1` → `@I1@ INDI`, `F1` → `@F1@ FAM`, `S1` → `@S1@ SOUR`.
- Use standard date qualifiers: `ABT`, `BEF`, `AFT`, `BET 1825 AND 1835`.
- Preserve maiden names inside `1 NAME Given /Surname/` and alternate spellings as secondary `1 NAME` lines.
- **Pedigree collapse:** Never duplicate an `INDI` record—point both `FAM` records to the same `@I...@` ID.
- **Living privacy:** In public exports, strip `BIRT` exact dates/places and `NOTE` text for anyone with `isLiving: true` (keep name + `RESI`/relationship only if authorized).

---

## 3. Structural Validation

Run after every edit or research merge:
```bash
python3 scripts/validate_tree.py path/to/familyTree.json
```
Structural validation checks graph integrity, chronology sanity, IDs, confidence tiers, and living-person privacy flags—it does **not** prove historical truth.
