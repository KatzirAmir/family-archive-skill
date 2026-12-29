#!/usr/bin/env python3
"""Zero-dependency Ashkenazi name-variant & Daitch-Mokotoff Soundex helper.

Expands Shem HaKodesh <-> Kinnui <-> Civil <-> English equivalents, computes
6-digit multi-branch Daitch-Mokotoff Soundex codes for surnames, and checks
the Ashkenazi Deceased-Grandparent Naming Rule.
"""

from __future__ import annotations

import argparse
import json
import re

# Representative core table (lowercase keys -> list of cross-layer equivalents)
NAME_GROUPS: list[dict[str, object]] = [
    {"hebrew": "Zvi / Tzvi", "yiddish": ["Hirsch", "Hersh", "Hershel"], "civil": ["Gersh", "Hersz", "Grigory", "Hermann"], "english": ["Harry", "Herman", "Henry"]},
    {"hebrew": "Aryeh", "yiddish": ["Leib", "Leyb", "Leiba"], "civil": ["Lev", "Lejba", "Lajos"], "english": ["Leon", "Louis", "Leo"]},
    {"hebrew": "Dov", "yiddish": ["Ber", "Beer", "Berl"], "civil": ["Berko", "Boris", "Bernat"], "english": ["Bernard", "Ben"]},
    {"hebrew": "Zeev", "yiddish": ["Wolf", "Vulf", "Velvel"], "civil": ["Vulf", "Wolff", "Farkas"], "english": ["William", "Walter"]},
    {"hebrew": "Shraga", "yiddish": ["Feivel", "Feibush"], "civil": ["Fajwel", "Fayvel"], "english": ["Philip", "Felix"]},
    {"hebrew": "Menachem", "yiddish": ["Mendel", "Motl"], "civil": ["Mendel", "Mano"], "english": ["Emanuel", "Manny", "Morris"]},
    {"hebrew": "Yehuda", "yiddish": ["Yudel", "Yudl", "Leib"], "civil": ["Juda", "Gyula", "Iuliu"], "english": ["Julius", "Louis", "Judah"]},
    {"hebrew": "Yaakov", "yiddish": ["Yankel", "Kopel", "Koppel"], "civil": ["Yankel", "Jakob", "Jacob", "Jankiel"], "english": ["Jacob", "Jack"]},
    {"hebrew": "Yitzchak", "yiddish": ["Itzik", "Itsko", "Itsek"], "civil": ["Icek", "Izak", "Izidor"], "english": ["Isaac", "Isadore", "Irving"]},
    {"hebrew": "Moshe", "yiddish": ["Movsha", "Mowsza", "Moishe"], "civil": ["Moisey", "Mojzesz", "Moricz"], "english": ["Morris", "Maurice", "Moses"]},
    {"hebrew": "Shmuel", "yiddish": ["Shmul", "Shmuil", "Shmulyk"], "civil": ["Szmul", "Samuel", "Sam"], "english": ["Samuel", "Sam"]},
    {"hebrew": "Mordechai", "yiddish": ["Motel", "Mordkha", "Mordko"], "civil": ["Morduch", "Mordko", "Marcus"], "english": ["Max", "Marcus", "Martin"]},
    {"hebrew": "Chaim", "yiddish": ["Khaim", "Haim"], "civil": ["Chaim", "Khaim", "Chajm"], "english": ["Hyman", "Charles", "Henry"]},
    {"hebrew": "Avraham", "yiddish": ["Avrom", "Abrasha", "Aba"], "civil": ["Abram", "Abraham", "Adolf"], "english": ["Abraham", "Abe", "Albert"]},
    {"hebrew": "Eliyahu", "yiddish": ["Eli", "Elye"], "civil": ["Eljasz", "Ilya", "Elek"], "english": ["Elias", "Eli", "Edward"]},
    {"hebrew": "Yechezkel", "yiddish": ["Chaskel", "Khatskel", "Heschel"], "civil": ["Chaskiel", "Ezekiel"], "english": ["Charles", "Henry", "Oscar"]},
    {"hebrew": "Shlomo", "yiddish": ["Shlioma", "Zalman", "Salomon"], "civil": ["Szlioma", "Salamon"], "english": ["Solomon", "Sol", "Sam"]},
    {"hebrew": "Shoshana", "yiddish": ["Reizel", "Reisel", "Rosa"], "civil": ["Rojza", "Roza", "Rozsi"], "english": ["Rose", "Rosa", "Rosalind"]},
    {"hebrew": "Esther", "yiddish": ["Etka", "Etl", "Etelka"], "civil": ["Ester", "Estera", "Etelka"], "english": ["Esther", "Estelle", "Ethel"]},
    {"hebrew": "Chana", "yiddish": ["Hana", "Hanka", "Khana"], "civil": ["Chana", "Hanna", "Anna"], "english": ["Anna", "Hannah", "Annie"]},
    {"hebrew": "Gittel", "yiddish": ["Gitel", "Gitla", "Gita"], "civil": ["Gita", "Gitla", "Gittel"], "english": ["Gertrude", "Augusta", "Gussie"]},
    {"hebrew": "Malka", "yiddish": ["Malke", "Milka"], "civil": ["Malka", "Malvina", "Amalia"], "english": ["Molly", "Mollie", "Malvina"]},
    {"hebrew": "Sara", "yiddish": ["Sora", "Sura", "Sari"], "civil": ["Sora", "Sura", "Sarlota"], "english": ["Sarah", "Sadie", "Sally"]},
    {"hebrew": "Rivka", "yiddish": ["Rokha", "Riva", "Rifka"], "civil": ["Rywka", "Riwka", "Rebeka"], "english": ["Rebecca", "Becky", "Regina"]},
    {"hebrew": "Tzipora", "yiddish": ["Feige", "Feigel", "Fani"], "civil": ["Cywia", "Fanny", "Fani"], "english": ["Fanny", "Celia", "Sophie"]},
    {"hebrew": "Dvorah", "yiddish": ["Dveira", "Duba", "Dobrish"], "civil": ["Dwojra", "Debora"], "english": ["Deborah", "Dora", "Dorothy"]},
    {"hebrew": "Yehudit", "yiddish": ["Yudit", "Idis", "Hudes"], "civil": ["Judes", "Judit", "Judith"], "english": ["Judith", "Ida", "Julia"]},
]

# Simplified official Daitch-Mokotoff table: token -> (start, before_vowel, other)
DM_TABLE: list[tuple[str, tuple[str | None, str | None, str | None]]] = [
    ("schtsch", ("2", "4", "4")),
    ("schtsh", ("2", "4", "4")),
    ("schch", ("2", "4", "4")),
    ("shtch", ("2", "4", "4")),
    ("shtsh", ("2", "4", "4")),
    ("stsch", ("2", "4", "4")),
    ("stsh", ("2", "4", "4")),
    ("strz", ("2", "4", "4")),
    ("strs", ("2", "4", "4")),
    ("szcs", ("2", "4", "4")),
    ("szdz", ("2", "4", "4")),
    ("szcz", ("2", "4", "4")),
    ("tsch", ("4", "4", "4")),
    ("tsh", ("4", "4", "4")),
    ("sch", ("4", "4", "4")),
    ("sht", ("2", "43", "43")),
    ("sh", ("4", "4", "4")),
    ("sz", ("4", "4", "4")),
    ("cz", ("4", "4", "4")),
    ("cs", ("4", "4", "4")),
    ("tz", ("4", "4", "4")),
    ("ts", ("4", "4", "4")),
    ("ds", ("4", "4", "4")),
    ("dz", ("4", "4", "4")),
    ("zh", ("4", "4", "4")),
    ("rz", ("94", "94", "94")),
    ("rs", ("94", "94", "94")),
    ("ch", ("5/4", "5/4", "5/4")),
    ("ck", ("5/45", "5/45", "5/45")),
    ("kh", ("5", "5", "5")),
    ("ph", ("7", "7", "7")),
    ("th", ("3", "3", "3")),
    ("ai", ("0", "1", None)),
    ("aj", ("0", "1", None)),
    ("ay", ("0", "1", None)),
    ("au", ("0", "7", None)),
    ("ei", ("0", "1", None)),
    ("ej", ("0", "1", None)),
    ("ey", ("0", "1", None)),
    ("eu", ("1", "1", None)),
    ("oi", ("0", "1", None)),
    ("oj", ("0", "1", None)),
    ("oy", ("0", "1", None)),
    ("ui", ("0", "1", None)),
    ("uj", ("0", "1", None)),
    ("uy", ("0", "1", None)),
    ("ia", ("1", None, None)),
    ("ie", ("1", None, None)),
    ("io", ("1", None, None)),
    ("iu", ("1", None, None)),
    ("a", ("0", None, None)),
    ("b", ("7", "7", "7")),
    ("c", ("5/4", "5/4", "5/4")),
    ("d", ("3", "3", "3")),
    ("e", ("0", None, None)),
    ("f", ("7", "7", "7")),
    ("g", ("5", "5", "5")),
    ("h", ("5", "5", None)),
    ("i", ("0", None, None)),
    ("j", ("1/4", "1/4", "1/4")),
    ("k", ("5", "5", "5")),
    ("l", ("8", "8", "8")),
    ("m", ("6", "6", "6")),
    ("n", ("6", "6", "6")),
    ("o", ("0", None, None)),
    ("p", ("7", "7", "7")),
    ("q", ("5", "5", "5")),
    ("r", ("9", "9", "9")),
    ("s", ("4", "4", "4")),
    ("t", ("3", "3", "3")),
    ("u", ("0", None, None)),
    ("v", ("7", "7", "7")),
    ("w", ("7", "7", "7")),
    ("x", ("5", "54", "54")),
    ("y", ("1", None, None)),
    ("z", ("4", "4", "4")),
]

VOWELS = set("aeiouy")


def dm_soundex(word: str) -> list[str]:
    clean = re.sub(r"[^a-z]", "", word.lower())
    if not clean:
        return []
    codes = [""]
    i = 0
    while i < len(clean):
        matched_token = ""
        matched_rule: tuple[str | None, str | None, str | None] = (None, None, None)
        for token, rule in DM_TABLE:
            if clean.startswith(token, i):
                matched_token = token
                matched_rule = rule
                break
        if not matched_token:
            i += 1
            continue
        is_start = i == 0
        next_idx = i + len(matched_token)
        before_vowel = next_idx < len(clean) and clean[next_idx] in VOWELS
        raw = matched_rule[0] if is_start else (matched_rule[1] if before_vowel else matched_rule[2])
        if raw is not None:
            branches = raw.split("/")
            new_codes = []
            for base in codes:
                for b in branches:
                    if not base or not base.endswith(b):
                        new_codes.append((base + b)[:6])
                    else:
                        new_codes.append(base)
            codes = list(dict.fromkeys(new_codes))
        i = next_idx
    return sorted({c.ljust(6, "0")[:6] for c in codes})


def find_name_group(given: str) -> list[dict[str, object]]:
    target = given.strip().lower()
    hits = []
    for grp in NAME_GROUPS:
        pool = [str(grp["hebrew"]).lower()]
        for key in ("yiddish", "civil", "english"):
            pool.extend(str(x).lower() for x in grp[key])  # type: ignore[union-attr]
        if any(target == item or target in item.split(" / ") for item in pool):
            hits.append(grp)
    return hits


def main() -> int:
    parser = argparse.ArgumentParser(description="Expand Ashkenazi given names & compute Daitch-Mokotoff codes.")
    parser.add_argument("--given", help="Given name to expand across Shem HaKodesh / Kinnui / Civil / English layers")
    parser.add_argument("--surname", help="Surname to encode with 6-digit Daitch-Mokotoff Soundex")
    parser.add_argument("--grandparent", help="Optional grandparent name to test Deceased-Grandparent Naming Rule")
    parser.add_argument("--grandparent-alive", action="store_true", help="Flag if grandparent was alive when child was born")
    args = parser.parse_args()

    result: dict[str, object] = {}
    if args.given:
        matches = find_name_group(args.given)
        result["given"] = args.given
        result["name_equivalents"] = matches if matches else "No built-in group match; check JewishGen Given Names DB."
    if args.surname:
        result["surname"] = args.surname
        result["daitch_mokotoff"] = dm_soundex(args.surname)
    if args.given and args.grandparent:
        g1 = {str(g["hebrew"]) for g in find_name_group(args.given)}
        g2 = {str(g["hebrew"]) for g in find_name_group(args.grandparent)}
        shared = sorted(g1 & g2)
        if shared and args.grandparent_alive:
            result["naming_rule_check"] = (
                f"CONFLICT: '{args.given}' and living grandparent '{args.grandparent}' share "
                f"{shared}. Traditional Ashkenazi custom avoids naming after a living grandparent."
            )
        elif shared:
            result["naming_rule_check"] = (
                f"INDIRECT EVIDENCE: '{args.given}' matches grandparent '{args.grandparent}' ({shared}) — "
                "suggests the grandparent likely died before the child's birth."
            )
        else:
            result["naming_rule_check"] = "No direct name-group overlap detected."

    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
