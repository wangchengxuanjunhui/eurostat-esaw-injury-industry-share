# -*- coding: utf-8 -*-
"""Independent anchor verification for STROBE_checklist_v0.3.md against Manuscript_draft_v0.3.md."""
import io
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
MS = os.path.join(BASE, "Manuscript_draft_v0.3.md")
ST = os.path.join(BASE, "STROBE_checklist_v0.3.md")

fails = []
checks = 0


def check(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)


ms_text = io.open(MS, encoding="utf-8").read()
ms = ms_text.splitlines()
check(len(ms) == 645, f"manuscript line count {len(ms)} != 645")
check(len(ms_text) == 98111, f"manuscript char count {len(ms_text)} != 98111")
check(len(ms_text.encode("utf-8")) == 98616,
      f"manuscript byte count {len(ms_text.encode('utf-8'))} != 98616")

anchors = {
    1: "DRAFT v0.3",
    3: "# Injury type composition of non-fatal and fatal occupational accidents",
    13: "## Abstract",
    15: "Injury type profiles of occupational accidents",
    17: "**Keywords:** Occupational accidents; Injury type; Severity; Eurostat; ESAW; Europe",
    21: "## 1. Introduction",
    35: "## 2. Data and methods",
    37: "### 2.1 Data source and indicators",
    49: "### 2.2 Sample construction and definitions",
    57: "### 2.3 Analysis plan and outcomes",
    65: "### 2.4 Statistical analysis",
    71: "### 2.5 Study size, bias and missing data",
    77: "## 3. Results",
    79: "### 3.1 Sample coverage, reporting completeness and flags",
    85: "### 3.2 National injury type composition",
    93: "### 3.3 Within-country-year FAT minus D_GE4 differences",
    101: "### 3.4 Changes between 2014 and 2024",
    107: "### 3.5 Sector-level D_GE4 composition and leading injury types",
    115: "### 3.6 Sector-level FAT composition and sector paired differences",
    125: "### 3.7 Between-country dispersion and fatal-count uncertainty",
    131: "### 3.8 Sensitivity analyses",
    147: "## 4. Discussion",
    167: "## 5. Conclusions",
    173: "## Declarations",
    197: "## References",
    222: "## Tables",
    631: "## Figure legends",
    645: "Internal working draft v0.3",
}
for n, key in anchors.items():
    check(key in ms[n - 1], f"anchor missing at L{n}: {key}")

tables = {
    224: "### Table 1.",
    255: "### Table 2.",
    327: "### Table 2B.",
    346: "### Table 3.",
    384: "### Table 3B.",
    403: "### Table 4.",
    441: "### Table 4B.",
    460: "### Table 5.",
    516: "### Table 6.",
    552: "### Table 7.",
    607: "### Table 8.",
}
for n, key in tables.items():
    check(ms[n - 1].startswith(key), f"table heading missing at L{n}: {key}")

notes = {253: "Note.", 325: "Note.", 344: "Note.", 382: "Note.", 401: "Note.",
         439: "Note.", 458: "Note.", 514: "Note.", 550: "Note.", 605: "Note.", 627: "Note."}
for n, key in notes.items():
    check(ms[n - 1].startswith(key), f"table note missing at L{n}: {key}")

for n, k in {633: "**Figure 1.**", 635: "**Figure 2.**", 637: "**Figure 3.**",
             639: "**Figure 4.**", 641: "**Figure 5.**"}.items():
    check(ms[n - 1].startswith(k), f"figure legend missing at L{n}: {k}")

refs = [ln for ln in ms[198:218] if ln.startswith("- ")]
check(len(refs) == 20, f"reference count {len(refs)} != 20")
check(any("von Elm" in r for r in refs), "von Elm STROBE reference missing")
check(any("Takala" in r for r in refs), "Takala reference missing")
check(any("10.2908/HSW_N2_07" in r for r in refs), "hsw_n2_07 reference missing")

m = re.search(r"## Abstract\s*\n\n(.*?)\n\n\*\*Keywords", ms_text, re.S)
check(m is not None, "abstract block not found")
if m:
    aw = len(m.group(1).split())
    check(aw == 196, f"abstract words {aw} != 196")
kw = re.search(r"\*\*Keywords:\*\*\s*(.*)", ms_text).group(1)
check(len([k.strip() for k in kw.split(";") if k.strip()]) == 6, "keywords count != 6")

placeholder_lines = [7, 9, 175, 179, 181, 183, 185, 187, 189, 191]
for n in placeholder_lines:
    s = ms[n - 1]
    check(("To be" in s or "to be" in s) and "[" in s, f"placeholder missing at L{n}")

facts = {
    15: ["41.81%", "39.93%", "45.13%", "41.25%", "+44.75", "+19.96", "-38.73",
         "+38.76", "+18.36", "-38.51", "20 pairs", "seven", "nominal q < 0.05",
         "11 sectors", "2014"],
    31: ["(i)", "(ii)", "(iii)", "(iv)", "descriptive and ecological", "zero shares"],
    39: ["hsw_n2_07", "10.2908/HSW_N2_07", "September 25, 2026", "December 25, 2026",
         "31 two-letter country codes", "EU27_2020", "unit NR", "2014 and 2024"],
    41: ["INJ010", "INJ120", "OTH", "UNK", "TOTAL", "D_GE4", "FAT"],
    47: ["s13", "TOTAL", "co-primary denominators", "coverage ratio", "not incidence rates"],
    51: ["TOTAL was greater than zero", "12-type sum was greater than zero", "at most 0.20",
         "0.10 and 0.05", "at least 20", "at least 10"],
    53: ["21 NACE one-digit sections", "11 sections with at least 10 main-sample countries",
         "A, B, C, E, F, G, H, I, M, N and O"],
    55: ["BE, EL, FR, NL and NO", "23 countries for D_GE4 and 17 for FAT",
         "27 and 19 countries"],
    59: ["December 25, 2026", "not publicly registered", "P1", "P2", "P3", "P4", "P5"],
    61: ["S1", "S2", "S3", "S4", "S5", "S6", "5 percentage points"],
    63: ["bootstrap 95% confidence interval excluded zero", "Benjamini–Hochberg q value",
         "11-sector family", "median 1 to 13.5"],
    67: ["2,000 replicates, seed 20261225", "Wilcoxon signed-rank", "20,000 permutations",
         "sign test", "country mean", "Wilson 95% binomial intervals"],
    69: ["Python 3.14.7", "NumPy 2.5.3", "pandas 3.1.1", "SciPy 1.18.1",
         "addendum_v02.py", "results_v02_addendum.json"],
    73: ["no a priori sample size or power calculation",
         "28 countries for D_GE4 and 20 countries for FAT",
         "28 countries for D_GE4 and 25 for FAT", "not imputed", "STROBE"],
    81: ["1,364 rows", "62", "28 entered the main sample", "20 entered the main sample",
         "IE (29 fatal accidents, all recorded as no information)",
         "LU (4 fatal accidents, all recorded as other)", "15 and 17 countries"],
    83: ["1.21%", "95.20% in CH", "4.56%", "57.05% in FR", "1.13%", "95.21% in CH",
         "4.03%", "74.10% in FR", "BE, EL, FR, NL and NO"],
    87: ["41.81%", "34.29–45.48", "39.93%", "24.55%", "17.47%"],
    89: ["45.13%", "26.59–55.30", "24.68%", "41.25%", "22.59%"],
    91: ["41.26%", "38.46%", "30.08%"],
    95: ["+44.75", "24.89–52.71", "0.0002", "0.0006", "+19.96", "-38.73",
         "+38.76", "+18.36", "-38.51"],
    97: ["+38.34", "+24.70", "-38.05"],
    99: ["+46.44", "+19.19", "-33.28"],
    103: ["+2.65", "0.2064", "+0.13", "0.5355", "-0.29", "0.3210"],
    105: ["+6.48", "0.1636", "+1.17", "-3.35", "0.4826", "no category had q < 0.05"],
    109: ["16 sections", "five sections", "no formal between-section comparison"],
    111: ["Six sections", "D (INJ010 33.33%", "H (32.79%", "J (30.77%", "K (32.60%",
          "Q (INJ030 34.03%", "and S (29.84%"],
    117: ["Eleven sections", "A (n = 17)", "O (15)", "1.0 to 13.5", "8/18", "14/15"],
    119: ["seven of the 11 sections", "58.33%", "46.43%", "42.86%"],
    121: ["all 11 sections had a negative median", "-33.57", "-30.98"],
    123: ["nominal q < 0.05", "+57.45", "+45.64", "+42.59"],
    127: ["15.53 points", "15.09 points", "38.03 points"],
    129: ["28.10% to 64.23%", "14.08% to 44.10%", "1.02% to 21.21%"],
    133: ["+39.15", "+19.04", "-38.32", "+38.76"],
    135: ["+43.06", "+20.72", "-38.12"],
    137: ["+39.76", "+24.61", "-39.76"],
    139: ["41.86%", "+43.06 to +46.44"],
    141: ["2.86", "16.67", "+37.68", "18.69–54.39"],
    143: ["30.71%", "27.61%", "21.31%", "1.01%", "8.35%", "28.65%", "32.83%", "EU27_2020"],
    149: ["41.81%", "45.13%", "44.75", "38.76", "19.96", "18.36", "38.73", "38.51",
          "20 paired countries"],
    151: ["central finding", "reported-total denominator",
          "did not include the ESAW event variables"],
    155: ["no injury type had a Benjamini–Hochberg q below 0.05", "no temporal trend is claimed"],
    157: ["4.03%", "1.13%", "30.71%", "41.81%"],
    159: ["safety engineering", "injury type statistics", "without identifying causes"],
    161: ["China", "cannot be treated as estimates for Chinese workplaces",
          "transferable elements are procedural"],
    163: ["This study has several limitations", "ecological analysis", "not publicly registered",
          "Molinero-Ruiz", "20 countries in 2024"],
    169: ["Across 31 European countries", "41.81%", "45.13%", "44.75"],
    193: ["STROBE"],
}
for n, keys in facts.items():
    for k in keys:
        check(k in ms[n - 1], f"fact missing at L{n}: {k}")

# ---- STROBE v0.3 checks ----
st_text = io.open(ST, encoding="utf-8").read()
st_lines = st_text.splitlines()
rows = [ln for ln in st_lines if re.match(r"^\| \d+[a-e]? \|", ln)]
check(len(rows) == 34, f"STROBE rows {len(rows)} != 34")
ids = [re.match(r"^\| (\d+[a-e]?) \|", r).group(1) for r in rows]
expected_ids = ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10",
                "11", "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c",
                "14a", "14b", "14c", "15", "16a", "16b", "16c", "17", "18",
                "19", "20", "21", "22"]
check(ids == expected_ids, "STROBE item ids mismatch")
statuses = [r.split("|")[4].strip() for r in rows]
check(statuses.count("Reported") == 32, f"Reported count {statuses.count('Reported')} != 32")
check(statuses.count("Pending") == 1, f"Pending count {statuses.count('Pending')} != 1")
check(statuses.count("N/A") == 1, f"N/A count {statuses.count('N/A')} != 1")
check(statuses[ids.index("6b")] == "N/A", "item 6b not N/A")
check(statuses[ids.index("22")] == "Pending", "item 22 not Pending")
check("| Reported | 32 |" in st_text and "| Pending | 1 |" in st_text
      and "| N/A | 1 |" in st_text, "summary table mismatch")
check("Manuscript_draft_v0.3.md" in st_text, "manuscript name missing")
check("manuscript v0.3" in st_lines[0], "title version missing")
check("645 行" in st_text and "98,111 字符" in st_text and "196 词" in st_text
      and "20 条文献" in st_text and "11 个表题" in st_text, "size facts missing")
check("## v0.2 修订在本清单的对应更新" in st_text, "v0.2 update section missing")
check("## v0.3 修订在本清单的对应更新" in st_text, "v0.3 update section missing")
check("## 后续步骤" in st_text, "next steps section missing")
for token in ["P1-new-1", "P1-new-2", "P2-new-1", "P2-1", "EU27_2020", "verify_strobe_v03.py"]:
    check(token in st_text, f"v0.3 token missing: {token}")

# every cited L number must exist in manuscript and rows must cite a location
row_map = {}
for r in rows:
    parts = r.split(" | ")
    rid = re.match(r"^\| (\d+[a-e]?) \|", r).group(1)
    row_map[rid] = r
    loc = r.split("|")[3]
    nums = [int(x) for x in re.findall(r"L(\d+)", loc)]
    check(bool(nums), f"row {rid} has no line anchor")
    for x in nums:
        check(1 <= x <= 645, f"row {rid} line anchor L{x} out of range")

# cited anchor content
for rid, n, key in [
    ("1a", 3, "descriptive ecological analysis"),
    ("1b", 15, "Injury type profiles"),
    ("2", 27, "Statistics Explained"),
    ("3", 31, "descriptive and ecological"),
    ("5", 39, "hsw_n2_07"),
    ("6a", 51, "at most 0.20"),
    ("7", 45, "Share"),
    ("9", 73, "not imputed"),
    ("10", 81, "1,364 rows"),
    ("12e", 141, "+37.68"),
    ("13a", 81, "28 entered the main sample"),
    ("14a", 87, "41.81%"),
    ("16a", 95, "+44.75"),
    ("16c", 129, "28.10% to 64.23%"),
    ("18", 149, "44.75"),
    ("20", 161, "China"),
    ("21", 169, "Across 31 European countries"),
    ("22", 191, "To be completed"),
]:
    check(key in ms[n - 1], f"cited anchor L{n} content changed: {key}")

# rows updated for v0.3 / v0.2 tokens
for rid, token in {
    "1b": "nominal q < 0.05",
    "18": "nominal q < 0.05",
    "12b": "L111",
    "12c": "L246–251",
    "12d": "EU27_2020",
    "14a": "Table 2B",
    "16a": "P1",
    "16b": "L627",
    "17": "Table 4B",
    "19": "Molinero-Ruiz",
    "20": "中国适用性",
    "21": "L169",
    "22": "Pending",
    "13c": "Figure1_source.csv",
    "14c": "非随访研究",
    "15": "Tables 5–6",
    "16c": "Wilson",
    "6a": "Table 1 L228–242",
    "7": "Table 3B",
    "8": "European Commission, Eurostat, 2013",
    "9": "L133–143",
    "10": "1,364",
    "11": "seed 20261225",
    "12a": "Python 3.14.7",
}.items():
    check(token in row_map[rid], f"row {rid} missing token {token}")

for bad in ["；", "“", "”", "——", "……"]:
    check(bad not in st_text, f"forbidden punctuation present: {bad!r}")

print(f"checks={checks} failures={len(fails)}")
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
