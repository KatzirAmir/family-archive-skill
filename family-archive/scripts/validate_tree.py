#!/usr/bin/env python3
"""Zero-dependency structural validator for familyTree.json.

Supports both the minimal data-contract schema and extended archival trees
(nested name objects, inline source citations, parentFamilyId/childIds aliases,
and affectedPersonIds conflict arrays).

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


def has_person_name(person: dict[str, Any]) -> bool:
    name = person.get("name")
    if isinstance(name, str):
        return bool(name.strip())
    if isinstance(name, dict):
        return any(
            isinstance(name.get(k), str) and name.get(k).strip()
            for k in ("full", "display", "given", "surname")
        )
    return bool(person.get("displayName"))


def extract_source_ids(items: Any) -> list[str]:
    if not isinstance(items, list):
        return []
    out: list[str] = []
    for item in items:
        if isinstance(item, str):
            out.append(item)
        elif isinstance(item, dict):
            sid = item.get("sourceId") or item.get("id")
            if isinstance(sid, str):
                out.append(sid)
    return out


def index_sources(raw_sources: Any) -> set[str]:
    if isinstance(raw_sources, dict):
        return set(raw_sources.keys())
    if isinstance(raw_sources, list):
        return {
            str(s["id"])
            for s in raw_sources
            if isinstance(s, dict) and isinstance(s.get("id"), str)
        }
    return set()


def get_parent_family_id(person: dict[str, Any]) -> str | None:
    return person.get("parentsFamilyId") or person.get("parentFamilyId")


def get_children_ids(family: dict[str, Any]) -> list[str]:
    children = family.get("childrenIds")
    if isinstance(children, list):
        return children
    alt = family.get("childIds")
    return alt if isinstance(alt, list) else []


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
    source_ids = index_sources(data.get("sources", {}))
    conflicts: list[dict[str, Any]] = data.get("conflicts", [])
    candidates: Any = data.get("candidates", {})

    proband_id = meta.get("probandId")
    if proband_id and proband_id not in persons:
        errors.append(f"metadata.probandId '{proband_id}' not found in persons")

    # Validate persons
    for pid, p in persons.items():
        if p.get("id") != pid:
            errors.append(f"Person key '{pid}' does not match id '{p.get('id')}'")
        if not has_person_name(p):
            errors.append(f"Person '{pid}' missing name")
        if p.get("sex") not in VALID_SEX:
            warnings.append(f"Person '{pid}' has unexpected sex '{p.get('sex')}'")
        conf = p.get("confidence")
        if conf not in VALID_TIERS:
            errors.append(f"Person '{pid}' has invalid confidence '{conf}'")
        if not isinstance(p.get("isLiving"), bool):
            warnings.append(f"Person '{pid}' missing boolean 'isLiving' privacy flag")

        # Parent/spouse family refs
        pfam = get_parent_family_id(p)
        if pfam is not None and pfam not in families:
            errors.append(f"Person '{pid}' parent family '{pfam}' not in families")
        for sfam in p.get("spouseFamilyIds", []):
            if sfam not in families:
                errors.append(f"Person '{pid}' spouseFamilyId '{sfam}' not in families")

        # Source refs (supports string IDs or inline citation objects)
        for sid in extract_source_ids(p.get("sources")):
            if source_ids and sid not in source_ids:
                errors.append(f"Person '{pid}' references unknown source '{sid}'")

        # Privacy check for living people
        if p.get("isLiving"):
            birth = p.get("birth")
            if isinstance(birth, dict) and isinstance(birth.get("date"), dict):
                raw = str(birth["date"].get("raw", ""))
                is_masked = bool(p.get("privacyMasked")) or "masked" in raw.lower()
                if not is_masked and len(raw) >= 8 and any(sep in raw for sep in ("-", "/")):
                    warnings.append(
                        f"Privacy notice: living person '{pid}' has an unmasked exact birth date ('{raw}'). "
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
        for sid in extract_source_ids(f.get("sources")):
            if source_ids and sid not in source_ids:
                errors.append(f"Family '{fid}' references unknown source '{sid}'")

        for cid in get_children_ids(f):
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
        pfam = get_parent_family_id(persons[pid])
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
    if isinstance(conflicts, list):
        for c in conflicts:
            if not isinstance(c, dict):
                continue
            cid = c.get("id", "<unnamed>")
            pids: list[str] = []
            if isinstance(c.get("personId"), str):
                pids.append(c["personId"])
            if isinstance(c.get("affectedPersonIds"), list):
                pids.extend(x for x in c["affectedPersonIds"] if isinstance(x, str))
            for pid in pids:
                if pid not in persons and not (isinstance(candidates, dict) and pid in candidates):
                    errors.append(f"Conflict '{cid}' references unknown person '{pid}'")

    # Validate quarantined candidates
    if isinstance(candidates, dict):
        for cand_id, cand in candidates.items():
            if not isinstance(cand, dict):
                continue
            if cand.get("confidence") == "proven":
                warnings.append(
                    f"Candidate '{cand_id}' is marked 'proven' but still quarantined in candidates"
                )
            target = cand.get("proposedLinkTo")
            if isinstance(target, str) and target not in persons:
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
    raw_sources = data.get("sources", {})
    raw_cands = data.get("candidates", {})
    counts = {
        "persons": len(data.get("persons", {})),
        "families": len(data.get("families", {})),
        "sources": len(raw_sources) if isinstance(raw_sources, (dict, list)) else 0,
        "conflicts": len(data.get("conflicts", [])),
        "candidates": len(raw_cands) if isinstance(raw_cands, (dict, list)) else 0,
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
