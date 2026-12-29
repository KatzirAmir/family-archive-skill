#!/usr/bin/env python3
"""Zero-dependency structural validator for familyTree.json.

Checks IDs, family references, cycles, chronology sanity, confidence tiers,
source/conflict links, and living-person privacy flags.
NOTE: Structural validation does NOT verify historical truth.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

VALID_TIERS = {"proven", "strong", "moderate", "speculative"}
VALID_SEX = {"M", "F", "U"}


def get_year(event: Any) -> int | None:
    if isinstance(event, dict):
        d = event.get("date")
        if isinstance(d, dict) and isinstance(d.get("year"), int):
            return d["year"]
    return None


def validate_tree(data: dict[str, Any]) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    for section in ("metadata", "persons", "families"):
        if section not in data or not isinstance(data[section], dict):
            errors.append(f"Missing or invalid top-level section: '{section}'")
    if errors:
        return errors, warnings

    meta = data["metadata"]
    persons: dict[str, Any] = data["persons"]
    families: dict[str, Any] = data["families"]
    sources: dict[str, Any] = data.get("sources", {})
    conflicts: list[dict[str, Any]] = data.get("conflicts", [])
    candidates: dict[str, Any] = data.get("candidates", {})

    proband_id = meta.get("probandId")
    if proband_id and proband_id not in persons:
        errors.append(f"metadata.probandId '{proband_id}' not found in persons")

    # Validate persons
    for pid, p in persons.items():
        if p.get("id") != pid:
            errors.append(f"Person key '{pid}' does not match id '{p.get('id')}'")
        if not p.get("name"):
            errors.append(f"Person '{pid}' missing name")
        if p.get("sex") not in VALID_SEX:
            warnings.append(f"Person '{pid}' has unexpected sex '{p.get('sex')}'")
        conf = p.get("confidence")
        if conf not in VALID_TIERS:
            errors.append(f"Person '{pid}' has invalid confidence '{conf}'")
        if not isinstance(p.get("isLiving"), bool):
            warnings.append(f"Person '{pid}' missing boolean 'isLiving' privacy flag")

        # Parent/spouse family refs
        pfam = p.get("parentsFamilyId")
        if pfam is not None and pfam not in families:
            errors.append(f"Person '{pid}' parentsFamilyId '{pfam}' not in families")
        for sfam in p.get("spouseFamilyIds", []):
            if sfam not in families:
                errors.append(f"Person '{pid}' spouseFamilyId '{sfam}' not in families")

        # Source refs
        for sid in p.get("sources", []):
            if sid not in sources:
                errors.append(f"Person '{pid}' references unknown source '{sid}'")

        # Privacy check for living people
        if p.get("isLiving"):
            birth = p.get("birth")
            if isinstance(birth, dict) and isinstance(birth.get("date"), dict):
                raw = str(birth["date"].get("raw", ""))
                if len(raw) >= 8 and any(sep in raw for sep in ("-", "/")):
                    warnings.append(
                        f"Privacy notice: living person '{pid}' has an exact birth date ('{raw}'). "
                        "Mask it before public/offline sharing."
                    )

        # Birth <= Death check
        by = get_year(p.get("birth"))
        dy = get_year(p.get("death"))
        if by is not None and dy is not None and dy < by:
            errors.append(f"Chronology error: person '{pid}' died ({dy}) before birth ({by})")

    # Validate families & parent-child chronology
    for fid, f in families.items():
        if f.get("id") != fid:
            errors.append(f"Family key '{fid}' does not match id '{f.get('id')}'")
        hid = f.get("husbandId")
        wid = f.get("wifeId")
        if hid is not None and hid not in persons:
            errors.append(f"Family '{fid}' husbandId '{hid}' not in persons")
        if wid is not None and wid not in persons:
            errors.append(f"Family '{fid}' wifeId '{wid}' not in persons")
        if f.get("confidence") not in VALID_TIERS:
            warnings.append(f"Family '{fid}' has invalid/missing confidence '{f.get('confidence')}'")
        for sid in f.get("sources", []):
            if sid not in sources:
                errors.append(f"Family '{fid}' references unknown source '{sid}'")

        for cid in f.get("childrenIds", []):
            if cid not in persons:
                errors.append(f"Family '{fid}' child '{cid}' not in persons")
                continue
            cby = get_year(persons[cid].get("birth"))
            if cby is None:
                continue
            for role, parent_id in (("father", hid), ("mother", wid)):
                if not parent_id or parent_id not in persons:
                    continue
                pby = get_year(persons[parent_id].get("birth"))
                pdy = get_year(persons[parent_id].get("death"))
                if pby is not None and cby < pby + 12:
                    warnings.append(
                        f"Chronology warning: child '{cid}' (b. {cby}) < 12 yrs after {role} '{parent_id}' (b. {pby})"
                    )
                if pdy is not None and cby > pdy + (1 if role == "father" else 0):
                    warnings.append(
                        f"Chronology warning: child '{cid}' (b. {cby}) born after {role} '{parent_id}' died ({pdy})"
                    )

    # Detect ancestor cycles
    def has_cycle(pid: str, visiting: set[str], visited: set[str]) -> bool:
        if pid in visiting:
            return True
        if pid in visited:
            return False
        visiting.add(pid)
        pfam = persons[pid].get("parentsFamilyId")
        if pfam and pfam in families:
            fam = families[pfam]
            for parent_id in (fam.get("husbandId"), fam.get("wifeId")):
                if parent_id and parent_id in persons and has_cycle(parent_id, visiting, visited):
                    return True
        visiting.remove(pid)
        visited.add(pid)
        return False

    visited: set[str] = set()
    for pid in persons:
        if has_cycle(pid, set(), visited):
            errors.append(f"Cycle detected in ancestor graph involving person '{pid}'")
            break

    # Validate conflicts
    for c in conflicts:
        cid = c.get("id", "<unnamed>")
        pid = c.get("personId")
        if pid and pid not in persons:
            errors.append(f"Conflict '{cid}' references unknown person '{pid}'")

    # Validate quarantined candidates
    for cand_id, cand in candidates.items():
        if cand.get("confidence") in {"proven"}:
            warnings.append(
                f"Candidate '{cand_id}' is marked 'proven' but still quarantined in candidates"
            )
        target = cand.get("proposedLinkTo")
        if target and target not in persons:
            warnings.append(f"Candidate '{cand_id}' proposedLinkTo '{target}' not in persons")

    return errors, warnings


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/validate_tree.py <path/to/familyTree.json>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"ERROR: Could not read JSON '{path}': {exc}", file=sys.stderr)
        return 2

    errors, warnings = validate_tree(data)
    counts = {
        "persons": len(data.get("persons", {})),
        "families": len(data.get("families", {})),
        "sources": len(data.get("sources", {})),
        "conflicts": len(data.get("conflicts", [])),
        "candidates": len(data.get("candidates", {})),
    }
    print(f"Validated {path} — {counts}")
    for w in warnings:
        print(f"  [WARN]  {w}")
    for e in errors:
        print(f"  [ERROR] {e}")

    if errors:
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    print(f"OK: 0 errors, {len(warnings)} warning(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
