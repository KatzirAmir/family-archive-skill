# Ashkenazi, Eastern & Central European Regional Guide

Ashkenazi research rarely fails because "everything burned." It fails because researchers search the wrong **imperial jurisdiction, script, surname law, or given-name layer**.

---

## 1. The 4-Layer Ashkenazi Name Stack

One person routinely appears under four different names across their lifetime:

| Layer | Where Used | Example (Male) | Example (Female) |
| :--- | :--- | :--- | :--- |
| **Hebrew (*Shem HaKodesh*)** | Torah *aliyot*, *ketubbot*, gravestones (`X ben/bat Y`) | *Zvi* / *Tzvi* | *Tzipora* |
| **Yiddish (*Kinnui*)** | Daily speech, Yizkor books, informal records | *Hirsch* / *Hershel* | *Feige* / *Feigel* |
| **Imperial / Civil** | Russian, Polish, German, Hungarian, Romanian registers | *Grigory* / *Gersh* / *Hersz* | *Fani* / *Cywia* |
| **Diaspora (US/UK/SA)** | Naturalizations, censuses, tombstones | *Harry* / *Herman* | *Fanny* / *Celia* / *Sophie* |

Run `python3 scripts/kinnui_dm_helper.py --given "<name>" --surname "<surname>"` to expand equivalents and compute **6-digit multi-branch Daitch-Mokotoff Soundex** codes (standard American Soundex breaks on Slavic/Yiddish clusters like `Sz`, `Cz`, `Sch`, `Ch`, `W/V`, `Owicz/Ovich`).

### Common *Shem HaKodesh* ↔ *Kinnui* Pairs
- *Aryeh* ↔ *Leib / Leyb / Leon / Louis* (lion)
- *Dov* ↔ *Ber / Beer / Bernard / Boris* (bear)
- *Zvi* ↔ *Hirsch / Hershel / Gersh / Harry / Herman* (deer)
- *Zeev* ↔ *Wolf / Vulf / William* (wolf)
- *Shraga* ↔ *Feivel / Feibush / Philip* (light)
- *Menachem* ↔ *Mendel / Emanuel / Manny*
- *Yehuda* ↔ *Leib / Yudel / Julius / Louis*
- *Yaakov* ↔ *Yankel / Kopel / Jacob / Jack*
- *Yitzchak* ↔ *Itzik / Itsko / Isadore / Irving*
- *Moshe* ↔ *Movsha / Mowsza / Morris / Maurice*
- *Shmuel* ↔ *Shmul / Shmuil / Sam / Samuel*
- *Mordechai* ↔ *Motel / Mordkha / Marcus / Max*
- *Chaim* ↔ *Khaim / Haim / Hyman / Charles*
- *Shoshana* ↔ *Reizel / Rosa / Rose*
- *Esther* ↔ *Etka / Etelka / Etl / Estelle*
- *Chana* ↔ *Hana / Hanka / Anna / Annie*
- *Gittel* ↔ *Gitel / Gitla / Gertrude / Augusta*
- *Malka* ↔ *Malke / Molly / Mollie / Malvina*
- *Sara* ↔ *Sora / Sura / Sarlota / Sadie / Sally*
- *Rivka* ↔ *Rokha / Rachel-Rivka / Rebecca*

---

## 2. Ashkenazi Deceased-Grandparent Naming Rule

- Traditional Ashkenazi custom names children strictly after **deceased** relatives—**never** after a living parent or grandparent.
- If a child born in `1882` shares a grandfather's *Shem HaKodesh* (or Yiddish/English equivalent), that is **strong indirect evidence the grandfather died before 1882**.
- Beware **double-branch pedigree collapse** (first-cousin marriages), which frequently reuse the shared grandparents' names across sibling lines.

---

## 3. Hereditary Surname Adoption Laws

Do not expect fixed hereditary surnames before these dates:
- **1787:** Austrian Galicia, Bukovina, Bohemia, Moravia, Greater Hungary (Joseph II Patent)
- **1804 / 1835 / 1844–45:** Russian Pale of Settlement (Lithuania, Belarus, Ukraine, Bessarabia)
- **1812:** Prussia (other German states 1809–1828)
- **1821:** Congress Poland (separate Jewish vital books began **1826**)
- **1834–35:** Courland (Latvia)
- **1870s:** Old Kingdom Romania (Moldavia / Wallachia)

---

## 4. The 10 Russian Revision Lists (*Revizskie Skazki*, 1719–1858)

Pale Jews appear systematically from the **5th Revision (1795)** through the **10th Revision (1858)** (plus 1860s–70s *dopolnitelnye* supplementary lists):
- **1795 (5th):** Post-Partition baseline; many households still list patronymics without surnames.
- **1811 (6th) TRAP:** **MALES ONLY** (tax/military roll before the Napoleonic invasion). Absence of women is structural, not an omission!
- **1816 (7th), 1834 (8th), 1850 (9th), 1858 (10th):** Full households listing ages, relationships, previous-revision cross-references, deaths (`умер в 1848`), and transfers (`переведен из №...`).
- **1897 All-Russian Census:** Strong survival in Lithuania (Kovno/Vilna), Belarus (Grodno/Minsk), Courland/Riga, and Bessarabia; spotty in central Ukraine and Congress Poland.

---

## 5. The 7-Region Research Blueprint

| Region | Key Jurisdictions & Borders | Core Record Spine | Critical Watch-Outs |
| :--- | :--- | :--- | :--- |
| **Litvak (Lithuania / Belarus)** | Kovno, Vilna, Grodno, Minsk, N. Suwałki (e.g., Švenčionys, Adutiškis, Kiemieliszki, Pinsk, Soly) | Revision Lists (1811–1858), 1874 Family Lists, 1897 Census, **LitvakSIG**, **LVIA Fond 515 / 728 / 1226**, Yizkor books | Towns shift between Russian Empire, interwar Poland, Lithuania & Belarus; cross-check **SA-SIG** for South African chain migration |
| **Congress Poland** | Warsaw, Łódź, Lublin, Zamość, Kielce, Radom, Kalisz | *Akta Stanu Cywilnego* (1808–25 in Catholic books; 1826–67 Polish prose; **1868–1917 Russian Cyrillic**), *Księgi Ludności Stałej*, **JRI-Poland Legacy**, **Geneteka**, **Szukaj w Archiwach** | **1868 Cyrillic Switch** + Julian/Gregorian double dates (`10/22 мая`); verify JRI-Poland index hits on original scans |
| **Galicia & Bukovina** | Western & Eastern Galicia, Bukovina (Lwów/Lviv, Brody, Tarnopol, Czernowitz) | *Metryki izraelickie* (German/Polish + *Hausnummer*), **AGAD Fond 300**, **TsDIAL Lviv**, **Gesher Galicia** Cadastres | **Religious-Only Marriage Trap** (children listed under mother's maiden surname!); check `doew-vienna` for WWI refugees |
| **Ukraine / Volhynia / Bessarabia** | Kiev, Volhynia (Dubno, Rivne), Podolia, Odessa, Bessarabia | Revision Lists, Crown Rabbi *metricheskie knigi* (Hebrew + Russian), **Rivne/DARO**, **TsDIAK**, 1897 Census | Dubno Jewish vital books sit in **Ukrainian** archives (Rivne/DARO), not Polish `szukajwarchiwach.gov.pl` |
| **Greater Hungary, Transylvania & Banat** | Budapest, Timișoara/Temesvár, Arad, Cluj, Bánffyhunyad/Huedin, Gyulakuta, Carpathian Ruthenia | Pre-1895 *anyakönyvek*, 1848 Jewish Census, Oct 1895+ civil registers, **HungarianRecords.com**, **DEGOB**, *Új Kelet*, *Arcanum* | **Magyarization (*Névváltoztatások*):** surname comes **FIRST**; search both German/Yiddish & Magyarized forms (*Klein→Kis, Weiss→Fehér, Schwartz→Fekete*); pre-WWI Hungary vs. post-1920 Romania |
| **Old Kingdom Romania** | Moldavia (Piatra-Neamț, Bacău, Iași), Wallachia/Muntenia (Brăila, Bucharest, Ploiești) | Romania Civil Registration (FamilySearch), **JOWBR** (`ROM-06473`, `ROM-10723`), **BJT Timișoara**, local press | Many educated families intermarried across Galicia, Vienna & France—check university, medical (*Praxis Medici*), and commercial directories |
| **Yekke Core (Germany, Bohemia, Moravia, Vienna) & France** | Prussia, Bohemia/Moravia, Vienna, Lyon/Paris | *Standesamt* (Prussia Oct 1874), *Familiantenbücher* (1726–1848), `doew-vienna`, `holocaust-cz`, `kramerius-cz`, French *état civil* (`archives.rhone.fr`) | Strip Nazi-forced **`Israel`/`Sara`** (Aug 1938) for pre-1938 records; watch Czech **`-ová`** female suffixes |

---

## 6. Anti-Myth Firewalls

1. **"Rich Jews bought pretty names (`Goldberg`), poor Jews got ugly names"** — *False* (debunked by Alexander Beider & Johannes Czakai). Commissions drew from standardized lexical pools, *kinnuim*, occupations, patronymics, and towns.
2. **Galician "illegitimate" children** — Usually means parents married **only religiously** (*chuppah ve-kiddushin*) without state marriage-tax compliance; Austrian registrars listed the child under the **mother's maiden surname** (`recte` / `vel` marginal notes often reveal the father).
3. **Silent Shoah Assumption** — Hundreds of thousands survived via **1941–42 Soviet Evacuation** (Uzbekistan, Kazakhstan, Urals) or **1940–41 NKVD deportation to Siberia** (often joining Anders' Army / *Tehran Children*). Always check evacuation lists, *OpenList*, and *Pamyat Naroda*, not only death lists.
4. **Endogamy DNA Inflation** — Ashkenazi endogamy inflates total shared `cM` via many tiny segments. Evaluate matches by **longest shared segment (≥ 15–20 cM)** and documentary convergence.
5. **Y-DNA vs. Paper Trail** — A genealogical paternal line alone never proves a specific Y-DNA haplogroup; DNA testing confirms biological lineage, and vice versa.
