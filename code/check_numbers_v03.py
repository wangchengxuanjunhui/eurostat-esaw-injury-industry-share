# -*- coding: utf-8 -*-
"""Numeric, table and citation assertions for Manuscript_draft_v0.3.md (round-012 candidate 1).

Independent re-derivation of table rows from 阶段2-Eurostat伤害类型行业/results_stage2.json.
"""
import json
import os
import re
import sys

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S2 = os.path.join(BASE, "阶段2-Eurostat伤害类型行业")
S3 = os.path.join(BASE, "阶段3-Eurostat伤害类型行业")

with open(os.path.join(S2, "results_stage2.json"), encoding="utf-8") as fh:
    R = json.load(fh)
with open(os.path.join(S3, "results_v02_addendum.json"), encoding="utf-8") as fh:
    A = json.load(fh)
with open(os.path.join(S3, "Manuscript_draft_v0.3.md"), encoding="utf-8") as fh:
    text = fh.read()
norm = text.replace("\u2212", "-").replace("\u2013", "-")
fails = []

CATS = ["INJ010", "INJ020", "INJ030", "INJ040", "INJ050", "INJ060",
        "INJ070", "INJ080", "INJ090", "INJ100", "INJ110", "INJ120"]
ORDER_GE4 = ["INJ010", "INJ030", "INJ020", "INJ050", "INJ060", "INJ120",
             "INJ040", "INJ110", "INJ070", "INJ090", "INJ100", "INJ080"]
ORDER_FAT = ["INJ120", "INJ050", "INJ020", "INJ080", "INJ010", "INJ110",
             "INJ060", "INJ030", "INJ040", "INJ070", "INJ090", "INJ100"]
FAT_INDS = ["A", "B", "C", "E", "F", "G", "H", "I", "M", "N", "O"]
SECTORS = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L",
           "M", "N", "O", "P", "Q", "R", "S", "T", "U"]


def check(cond, msg):
    if not cond:
        fails.append(msg)


def f2(x):
    return f"{x * 100:.2f}"


def pc(x):
    return f"{x * 100:.2f}%"


def rg(a, b):
    return f"{a * 100:.2f}–{b * 100:.2f}"


def sp(x):
    v = x * 100
    if abs(v) < 0.005:
        return "0.00"
    return f"{v:+.2f}"


def mn(x, geo):
    return f"{x * 100:.2f} ({geo})"


def pfmt(p):
    return "<0.0001" if p < 0.0001 else f"{p:.4f}"


def has(s):
    return s in text or s in norm


def row(header, cells):
    return "| " + " | ".join(str(c) for c in cells) + " |"


# 1. Draft header and abstract
check("DRAFT v0.3" in text, "missing DRAFT v0.3 header")
check("目标刊推荐.md" in text, "missing journal re-selection note")
m = re.search(r"## Abstract\s*\n\n(.*?)\n\n\*\*Keywords", text, re.S)
check(m is not None, "abstract block not found")
abstract = m.group(1) if m else ""
aw = len(abstract.split())
check(150 <= aw <= 200, f"abstract word count {aw} outside 150-200")
check(re.search(r"\*\*Keywords:\*\*\s*(.*)", text) is not None, "keywords missing")
kw = re.search(r"\*\*Keywords:\*\*\s*(.*)", text).group(1)
check(1 <= len([k.strip() for k in kw.split(";") if k.strip()]) <= 6, "keywords count")

# 2. Sample flow (Table 1)
sf = R["sample_flow"]
check("1,364" in text, "grid rows 1,364 missing")
for key, yr, sev in [("2014_D_GE4", 2014, "D_GE4"), ("2014_FAT", 2014, "FAT"),
                     ("2024_D_GE4", 2024, "D_GE4"), ("2024_FAT", 2024, "FAT")]:
    v = sf["by_year_sev"][key]
    f20 = str(v["fat_ge20"]) if sev == "FAT" else "–"
    f10 = str(v["fat_ge10"]) if sev == "FAT" else "–"
    r = row("", [yr, sev, v["has_total"], v["valid"], v["main"], v["thr10"], v["thr5"], f20, f10])
    check(has(r), f"Table 1 Panel A row missing: {r}")
    u = v["unk"]
    r = row("", [yr, sev, u["n"], pc(u["median"]), f"{pc(u['q1'])}–{pc(u['q3'])}",
                 f"{pc(u['max'])} ({u['max_geo']})", u["n_gt10"], u["n_gt20"]])
    check(has(r), f"Table 1 Panel C row missing: {r}")
for s in ["28", "20", "25", "CH, NO, SE", "CH, DK, FR, LU, NO, SE", "BE, CH, CZ, DK, FR, HR, IT, NO",
          "IE (29 fatal accidents, all UNK)", "LU (4 fatal accidents, all OTH)"]:
    check(s in text, f"sample-flow fact missing: {s}")

# 3. Table 2 rows
for key, sev, order in [("composition_2024", "D_GE4", ORDER_GE4), ("composition_2024", "FAT", ORDER_FAT),
                        ("composition_2014", "D_GE4", ORDER_GE4), ("composition_2014", "FAT", ORDER_FAT)]:
    for c in order:
        x = R[key][sev][c]
        r = row("", [c, x["n"], f2(x["median"]), rg(x["q1"], x["q3"]),
                     rg(x["ci95"][0], x["ci95"][1]),
                     mn(x["min"], x["min_geo"]), mn(x["max"], x["max_geo"])])
        check(has(r), f"Table 2 row missing ({key} {sev} {c}): {r}")

# 4. Table 3 rows
for yr in ["2024", "2014"]:
    cats = R["paired_fat_minus_ge4"][yr]
    for c in sorted(CATS, key=lambda cc: -cats[cc]["median"]):
        x = cats[c]
        loc = f"{sp(x['min'])} ({x['min_geo']}); {sp(x['max'])} ({x['max_geo']})"
        r = row("", [c, x["n"], sp(x["median"]), f"{sp(x['q1'])} to {sp(x['q3'])}",
                     f"{x['n_pos']}/{x['n_neg']}/{x['n_zero']}", loc,
                     f"{sp(x['ci95'][0])} to {sp(x['ci95'][1])}",
                     pfmt(x["wilcoxon"]["p_two_sided"]),
                     pfmt(x["permutation_median"]["p_two_sided"]),
                     pfmt(x["sign_test"]["p_two_sided"]),
                     pfmt(x["q_wilcoxon_bh"])])
        check(has(r), f"Table 3 row missing ({yr} {c}): {r}")

# 5. Table 4 rows
order_map = {
    "D_GE4": ["INJ010", "INJ120", "INJ020", "INJ080", "INJ090", "INJ110",
              "INJ100", "INJ070", "INJ040", "INJ060", "INJ030", "INJ050"],
    "FAT": ["INJ120", "INJ010", "INJ020", "INJ030", "INJ040", "INJ070",
            "INJ090", "INJ100", "INJ110", "INJ060", "INJ080", "INJ050"],
}
for sev in ["D_GE4", "FAT"]:
    for c in order_map[sev]:
        x = R["change_2014_2024"][sev][c]
        r = row("", [c, x["n"], sp(x["median"]), f"{sp(x['q1'])} to {sp(x['q3'])}",
                     f"{x['n_up']}/{x['n_down']}/{x['n_zero']}",
                     f"{sp(x['ci95'][0])} to {sp(x['ci95'][1])}",
                     pfmt(x["wilcoxon"]["p_two_sided"]),
                     pfmt(x["permutation_median"]["p_two_sided"]),
                     pfmt(x["sign_test"]["p_two_sided"]),
                     pfmt(x["q_wilcoxon_bh"])])
        check(has(r), f"Table 4 row missing ({sev} {c}): {r}")

# 6. Table 5 rows
for s in SECTORS:
    v = R["industry_D_GE4"]["2024"][s]
    cells = [s, v["n"]] + [f2(v["cats"][c]["median"]) for c in CATS]
    check(has(row("", cells)), f"Table 5A row missing: {s}")
    r = row("", [s, v["n"], v["top1"], f2(v["top1_median"]), v["top2"],
                 f2(v["top2_median"]), f2(v["top_gap"]), "Yes" if v["tie_top_two"] else "No"])
    check(has(r), f"Table 5B row missing: {s}")

# 7. Table 6 rows
for s in FAT_INDS:
    v = R["industry_FAT"]["2024"][s]
    cells = [s, v["n"], f"{v['count_median']:.1f}", v["lt10"], v["lt20"]] + \
            [f2(v["cats"][c]["median"]) for c in CATS]
    check(has(row("", cells)), f"Table 6A row missing: {s}")
    ip = R["industry_paired_fat_minus_ge4_2024"][s]
    a, b = ip["INJ010"], ip["INJ120"]
    r = row("", [s, a["n"], sp(a["median"]),
                 f"{sp(a['ci95'][0])} to {sp(a['ci95'][1])}",
                 f"{a['n_pos']}/{a['n_neg']}", pfmt(a["wilcoxon"]["p_two_sided"]),
                 pfmt(a["q_industry_bh"]), sp(b["median"]),
                 f"{sp(b['ci95'][0])} to {sp(b['ci95'][1])}",
                 f"{b['n_pos']}/{b['n_neg']}", pfmt(b["wilcoxon"]["p_two_sided"]),
                 pfmt(b["q_industry_bh"])])
    check(has(r), f"Table 6B row missing: {s}")

# 8. Table 7 rows
for key, order in [("2024_D_GE4", ORDER_GE4), ("2024_FAT", ORDER_FAT)]:
    for c in order:
        x = R["dispersion"][key][c]
        r = row("", [c, x["n"], f2(x["median"]), rg(x["q1"], x["q3"]),
                     f2(x["iqr_pp"]), mn(x["min"], x["min_geo"]),
                     mn(x["max"], x["max_geo"]), f2(x["range_pp"])])
        check(has(r), f"Table 7 row missing ({key} {c}): {r}")
for c in ORDER_FAT:
    x = R["wilson_2024_fat_summary"][c]
    r = row("", [c, pc(x["lo_median"]), pc(x["hi_median"]), x["n"]])
    check(has(r), f"Table 7C row missing ({c}): {r}")

# 9. Prose critical numbers (from JSON)
p24 = R["paired_fat_minus_ge4"]["2024"]
p14 = R["paired_fat_minus_ge4"]["2014"]
ch = R["change_2014_2024"]
for c in ["INJ120", "INJ050", "INJ010", "INJ030", "INJ020", "INJ080", "INJ110"]:
    check(sp(p24[c]["median"]) in text, f"2024 paired median {c} missing")
    check(rg(p24[c]["ci95"][0], p24[c]["ci95"][1]).replace("–", "–") in text or
          f"{sp(p24[c]['ci95'][0])} to {sp(p24[c]['ci95'][1])}" in norm,
          f"2024 paired CI {c} missing")
for c in ["INJ120", "INJ050", "INJ010", "INJ030", "INJ020", "INJ080"]:
    check(sp(p14[c]["median"]) in text, f"2014 paired median {c} missing")
check("+44.75" in text and "+19.96" in text and "-38.73" in text, "P1-P3 2024 missing")
check("+38.34" in text and "+24.70" in text and "-38.05" in text, "S1 2014 missing")
check("+6.45" not in text and "28.77" not in text, "round-011 numbers leaked into round-012 text")
check(sp(ch["D_GE4"]["INJ010"]["median"]) == "+2.06" and "+2.06" in text, "D_GE4 INJ010 change missing")
check("+5.97" in text and "+1.17" in text and "-3.18" in text, "FAT changes missing")
check("-20.88" in text and "-16.37" in text and "+4.86" in text and "+1.94" in text, "paired supporting values missing")

sens = R["sensitivity"]
# denominators
check("+39.15" in text and "+18.36" in text and "+24.27" in text and "-32.60" in text,
      "denominator sensitivity values missing")
# thresholds
u = sens["unk_threshold"]
for key in ["2024_thr10", "2024_thr05", "2014_thr10", "2014_thr05"]:
    for c in ["INJ120", "INJ050", "INJ010"]:
        check(sp(u[key]["paired_fat_minus_ge4"][c]["median"]) in text,
              f"unk threshold value missing {key} {c}")
# fat count thresholds
fct = sens["fat_count_threshold"]
for key in ["2024_ge20", "2024_ge10", "2014_ge20", "2014_ge10"]:
    for c in ["INJ120", "INJ050", "INJ010"]:
        check(sp(fct[key]["paired"][c]["median"]) in text,
              f"fat count threshold value missing {key} {c}")
# b flag
bf = sens["b_flag_2014_exclusion"]
for c in ["INJ120", "INJ050", "INJ010"]:
    check(sp(bf["paired_2014_excl_b"][c]["median"]) in text, f"b-flag paired value missing {c}")
# fixed panel
fp = sens["fixed_common_panel"]
check(fp["D_GE4"]["n_common"] == 27 and fp["FAT"]["n_common"] == 19, "fixed panel n")
check(f2(fp["D_GE4"]["medians_2024"]["INJ010"]) in text, "fixed panel D_GE4 median missing")
# leave one out
l1 = sens["leave_one_country"]
for yr in ["paired_2024", "paired_2014"]:
    for c in ["INJ120", "INJ050", "INJ010"]:
        r0, r1 = l1[yr][c]["range"]
        check(f"{sp(r0)} to {sp(r1)}" in text,
              f"leave-one-out range missing {yr} {c}: {sp(r0)} to {sp(r1)}")
# count weighted
cw = sens["count_weighted"]["paired_2024"]
check(sp(cw["INJ120"]["weighted_mean"]) in text and sp(cw["INJ050"]["weighted_mean"]) in text and
      sp(cw["INJ010"]["weighted_mean"]) in text, "count-weighted values missing")
# eu27
eu = sens["eu27_benchmark"]
check(f2(eu["2024_D_GE4"]["eu27_share_s12"]["INJ010"]) in text, "EU27 2024 D_GE4 INJ010 missing")
check(f2(eu["2024_FAT"]["eu27_share_s12"]["INJ120"]) in text, "EU27 2024 FAT INJ120 missing")
# excluding DE IS IT
ex = sens["exclude_DE_IS_IT"]
check(sp(ex["paired_2024"]["by_cat"]["INJ120"]["median"]) in text, "exclude DE IS IT INJ120 missing")
check(sp(ex["paired_2024"]["by_cat"]["INJ050"]["median"]) in text, "exclude DE IS IT INJ050 missing")
check(sp(ex["paired_2024"]["by_cat"]["INJ010"]["median"]) in text, "exclude DE IS IT INJ010 missing")

# 10. References: 20 entries, 3 PSEP self-citations, all cited in body
refs_block = text.split("## References", 1)[1].split("---\n\n## Tables", 1)[0]
refs = [ln for ln in refs_block.splitlines() if ln.strip().startswith("- ")]
check(len(refs) == 20, f"reference count {len(refs)} != 20")
ps = [r for r in refs if "Process Saf. Environ. Prot." in r]
check(len(ps) == 3, f"PSEP self-citations {len(ps)} != 3")
check(any("Attwood" in r for r in ps) and any("Fu" in r for r in ps) and any("Wang" in r for r in ps),
      "PSEP self-citation identities")
body = text.split("## References", 1)[0]
for surname in ["Attwood", "Aydoğan", "Bellamy", "Castaldo", "Coelho", "European Commission",
                "Eurostat", "Fu", "Isik", "Jacinto", "Kreshpaj", "Manni", "Merisalu", "Mitrevska",
                "Molinero-Ruiz", "Salminen", "Takala", "von Elm", "Wang"]:
    check(surname in body, f"reference {surname} not cited in body")

# 11. Table count and figure legend count
check(len(re.findall(r"^### Table \d+[A-Z]?\.", text, re.M)) == 11, "table count != 11")
check(len(re.findall(r"^\*\*Figure \d+\.\*\*", text, re.M)) == 5, "figure legend count != 5")
check("INJ035" not in text, "typo INJ035 present")

# 12. Forbidden drafting residue and sector-assignment sanity
for bad in ["TODO", "TBD", "XXX", "N/Aplaceholder"]:
    check(bad not in text, f"residue {bad}")
check("highest" not in abstract and "manufacturing" not in abstract, "abstract superlative or sector claim removed")
check("construction had the highest D_GE4 wound" not in abstract, "abstract sector misattribution")
ind = R["industry_D_GE4"]["2024"]
n_inj010_lead = sum(1 for s in SECTORS if ind[s]["top1"] == "INJ010")
n_inj030_lead = sum(1 for s in SECTORS if ind[s]["top1"] == "INJ030")
check(n_inj010_lead == 16 and n_inj030_lead == 5, "leading type counts")
ties = [s for s in SECTORS if ind[s]["tie_top_two"]]
check(ties == ["D", "H", "J", "K", "Q", "S"], f"tie sectors {ties}")
check("Six sections had a gap below 5 percentage points" in text, "ties sentence")
for s in ["A", "B", "C", "E", "F", "G", "H", "I", "M", "N", "O"]:
    for cat in ["INJ010", "INJ060"]:
        check(R["industry_FAT"]["2024"][s]["cats"][cat]["median"] == 0.0,
              f"expected zero FAT median {s} {cat}")
check("wounds and burns were 0.00% in all 11 sections" in text, "FAT zero wound/burn sentence")
check("q = 0.4117 and 0.8590" in text and "q = 0.0770" in text, "sector P5 q values in prose")


# 13. v0.2: co-primary reported-total denominator and restricted trend sample
def ci2(ci):
    return "%.2f to %.2f" % (ci[0] * 100, ci[1] * 100)

for c in CATS:
    cells = [c]
    for key in ("2024_D_GE4", "2024_FAT", "2014_D_GE4", "2014_FAT"):
        cells.append(f2(A["composition_by_denominator"][key]["s12"][c]["median"]))
        cells.append(f2(A["composition_by_denominator"][key]["total"][c]["median"]))
    check(has(row("", cells)), "Table 2B row missing: " + c)

p24t = A["paired_total_denominator"]["2024"]
p14t = A["paired_total_denominator"]["2014"]
for c in sorted(CATS, key=lambda cc: -p24t[cc]["median"]):
    a, b = p24t[c], p14t[c]
    cells = [c, sp(a["median"]), ci2(a["ci95"]), "%d/%d/%d" % (a["n_pos"], a["n_neg"], a["n_zero"]), pfmt(a["q_wilcoxon_bh"]),
             sp(b["median"]), ci2(b["ci95"]), "%d/%d/%d" % (b["n_pos"], b["n_neg"], b["n_zero"]), pfmt(b["q_wilcoxon_bh"])]
    check(has(row("", cells)), "Table 3B row missing: " + c)

g4 = A["trend_restricted_bflag"]["D_GE4_s12"]
fa = A["trend_restricted_bflag"]["FAT_s12"]
check(g4["n_pairs"] == 23 and fa["n_pairs"] == 17, "restricted trend n")
for c in CATS:
    a, b = g4[c], fa[c]
    cells = [c, sp(a["median"]), ci2(a["ci95"]), "%d/%d/%d" % (a["n_up"], a["n_down"], a["n_zero"]), pfmt(a["q_wilcoxon_bh"]),
             sp(b["median"]), ci2(b["ci95"]), "%d/%d/%d" % (b["n_up"], b["n_down"], b["n_zero"]), pfmt(b["q_wilcoxon_bh"])]
    check(has(row("", cells)), "Table 4B row missing: " + c)

for s in ["co-primary denominators", "39.93", "41.25", "22.59", "3.15", "24.69", "23.93", "5.56",
          "40.02", "24.42", "15.12", "+38.76", "+18.36", "-38.51", "+24.27", "+21.39", "-32.60",
          "+2.65", "0.2064", "+6.48", "0.1636", "+2.94", "+5.16", "Table 2B", "Table 3B", "Table 4B",
          "ranged from 8/18 in F to 14/15 in O", "8 of 18 to 14 of 15 countries", "up to 14 of 15 countries"]:
    check(s in text, "v0.2 number or label missing: " + s)

# absence of v0.1 claims that Gate B challenged
for bad in ["deserve priority", "inspection targeting", "The pattern held across 11 sectors",
            "with the highest median shares in manufacturing", "consistently across countries, sectors and years",
            "may have shifted within severe types", "had the highest median FAT share",
            "had the highest median shares"]:
    check(bad not in text, "challenged v0.1 claim still present: " + bad)

# sector claims from source JSON
ip = R["industry_paired_fat_minus_ge4_2024"]
cis = ["A", "B", "C", "E", "F", "G", "H", "I", "M", "N", "O"]
check(all(ip[s]["INJ010"]["n_neg"] > ip[s]["INJ010"]["n_pos"] for s in cis), "P4 signs")
check(sum(1 for s in cis if ip[s]["INJ120"].get("q_industry_bh", 1.0) < 0.05) == 7, "P5 q<0.05 count 7")
check("negative in all 11" in text and "q < 0.05 in seven" in text, "v0.3 sector claim wording")

# 14. v0.3: Gate B re-review items (P1-new-1, P1-new-2, P2-new-1) and P2-1 positioning
check("nominal q < 0.05; descriptive" in abstract, "P1-new-1 abstract nominal/descriptive label missing")
check("Injury type composition differed consistently by severity across Europe." in abstract,
      "abstract final sentence not shortened to v0.3 version")

sec35 = text.split("### 3.5 ", 1)[1].split("### 3.6 ", 1)[0]
check("highest" not in sec35 and "lowest" not in sec35,
      "P1-new-2 ranking-style highest/lowest still present in section 3.5")
check("observed country-median share was largest" in sec35,
      "P1-new-2 descriptive largest wording missing in section 3.5")
check("no formal between-section comparison was performed" in sec35,
      "P1-new-2 descriptive no-formal-comparison caveat missing in section 3.5")
check("no formal between-section comparison or ranking was performed" in sec35,
      "P1-new-2 no-formal-ranking caveat missing in section 3.5")
check("were highest in" not in sec35, "P1-new-2 'were highest in' residue in section 3.5")

check("positive with nominal q < 0.05 in seven (descriptive)" in text,
      "P1-new-1 discussion nominal/descriptive label missing")
check("positive median differences with nominal q < 0.05 were found in H" in text,
      "P1-new-1 section 3.6 nominal label missing")
check("Leading type is the type with the largest country median." in text and
      "the type with the highest country median" not in text,
      "P1-new-2 Table 5 note not updated to largest")

check("population-weighted total of the reporting countries" in text and
      "external same-denominator benchmark (Table 8, S11)" in text,
      "P2-1 EU27 positioning sentence missing in section 3.8")
check("not an analysis unit of the country-level paired design" in text,
      "P2-1 EU27 positioning note missing in Table 8 note")

check("transferability to China requires caution" in text,
      "P2-new-1 China applicability paragraph missing")
check("mapping the national injury classification onto the 12 ESAW categories" in text,
      "P2-new-1 China applicability mapping sentence missing")
check("reporting the unspecified share and the excluded units" in text,
      "P2-new-1 transferable elements sentence missing")

check("check_numbers_v03.py" in text and "门禁核验_v0.3.md" in text,
      "v0.3 footer traceability pointer missing")

print(f"abstract_words={aw} references={len(refs)} psep_self_citations={len(ps)}")
print(f"FAILS {len(fails)}")
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
