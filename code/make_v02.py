# -*- coding: utf-8 -*-
"""Generate Manuscript_draft_v0.2.md for round-012 candidate 1 (Eurostat ESAW hsw_n2_07).

v0.2 responds to Gate B adversarial review of v0.1 (对抗自审_v01.md):
P0-1 target-journal scope (handled in 目标刊推荐.md), P0-2 denominator labelling and
co-primary reported-total denominator, P0-3 sector fatal over-interpretation,
P0-4 time comparison restriction, P1-1..P1-5 wording/interpretation, plus P2 items
where they need no new data.
All replacements must match exactly once; tables 2B/3B/4B are generated from
results_v02_addendum.json. Writes make_v02_check.json.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
S3 = HERE.parent.parent / "论文流水线" / "阶段3-Eurostat伤害类型行业"
SRC = S3 / "Manuscript_draft_v0.1.md"
DST = S3 / "Manuscript_draft_v0.2.md"
ADD = json.loads((S3 / "results_v02_addendum.json").read_text(encoding="utf-8"))
CHECK = HERE / "make_v02_check.json"

CATS = ["INJ010", "INJ020", "INJ030", "INJ040", "INJ050", "INJ060",
        "INJ070", "INJ080", "INJ090", "INJ100", "INJ110", "INJ120"]


def f2(x):
    return "%.2f" % (x * 100)


def sp(x):
    v = x * 100
    if abs(v) < 0.005:
        return "0.00"
    return "%+.2f" % v


def ci2(ci):
    return "%.2f to %.2f" % (ci[0] * 100, ci[1] * 100)


def pfmt(p):
    return "<0.0001" if p < 0.0001 else "%.4f" % p


def build_table_2b():
    L = ["### Table 2B. National injury type composition under the 12-type sum (s12) and the reported total (TOTAL) denominators, main samples, 2024 and 2014 (median share, %)", "",
         "| Injury type | 2024 D_GE4 s12 | 2024 D_GE4 TOTAL | 2024 FAT s12 | 2024 FAT TOTAL | 2014 D_GE4 s12 | 2014 D_GE4 TOTAL | 2014 FAT s12 | 2014 FAT TOTAL |",
         "|---|---|---|---|---|---|---|---|---|"]
    for c in CATS:
        cells = [c]
        for key in ("2024_D_GE4", "2024_FAT", "2014_D_GE4", "2014_FAT"):
            cells.append(f2(ADD["composition_by_denominator"][key]["s12"][c]["median"]))
            cells.append(f2(ADD["composition_by_denominator"][key]["total"][c]["median"]))
        L.append("| " + " | ".join(cells) + " |")
    L.append("")
    L.append("Note. s12 = share of the sum of the 12 classified injury types. TOTAL = share of the official reported total, which includes the other specified (OTH) and no information (UNK) categories in the denominator. National main samples: 2024 D_GE4 n = 28, 2024 FAT n = 20, 2014 D_GE4 n = 28, 2014 FAT n = 25. Values are medians across countries of each country's share. Source: results_v02_addendum.json (composition_by_denominator).")
    return "\n".join(L)


def build_table_3b():
    p24 = ADD["paired_total_denominator"]["2024"]
    p14 = ADD["paired_total_denominator"]["2014"]
    order = sorted(CATS, key=lambda c: -p24[c]["median"])
    L = ["### Table 3B. Within-country-year FAT minus D_GE4 differences under the reported total (TOTAL) denominator, 2024 and 2014 (percentage points)", "",
         "| Injury type | 2024 median (pp) | 2024 95% CI | 2024 positive/negative/equal | 2024 BH q | 2014 median (pp) | 2014 95% CI | 2014 positive/negative/equal | 2014 BH q |",
         "|---|---|---|---|---|---|---|---|---|"]
    for c in order:
        a, b = p24[c], p14[c]
        cells = [c, sp(a["median"]), ci2(a["ci95"]), "%d/%d/%d" % (a["n_pos"], a["n_neg"], a["n_zero"]), pfmt(a["q_wilcoxon_bh"]),
                 sp(b["median"]), ci2(b["ci95"]), "%d/%d/%d" % (b["n_pos"], b["n_neg"], b["n_zero"]), pfmt(b["q_wilcoxon_bh"])]
        L.append("| " + " | ".join(cells) + " |")
    L.append("")
    L.append("Note. Difference = FAT share minus D_GE4 share, each expressed as a percentage of the reported total (TOTAL), which includes OTH and UNK in the denominator. 2024 n = 20 paired country-years; 2014 n = 25. CI = bootstrap 95% percentile interval (2,000 replicates, seed 20261225). BH q values are computed within the 12-type family from the two-sided Wilcoxon p values. Source: results_v02_addendum.json (paired_total_denominator).")
    return "\n".join(L)


def build_table_4b():
    g = ADD["trend_restricted_bflag"]["D_GE4_s12"]
    f = ADD["trend_restricted_bflag"]["FAT_s12"]
    L = ["### Table 4B. Within-country paired change from 2014 to 2024 in the primary trend sample excluding the 2014 break-in-series flagged countries (percentage points)", "",
         "| Injury type | D_GE4 median change (pp) | D_GE4 95% CI | D_GE4 up/down/equal | D_GE4 BH q | FAT median change (pp) | FAT 95% CI | FAT up/down/equal | FAT BH q |",
         "|---|---|---|---|---|---|---|---|---|"]
    for c in CATS:
        a, b = g[c], f[c]
        cells = [c, sp(a["median"]), ci2(a["ci95"]), "%d/%d/%d" % (a["n_up"], a["n_down"], a["n_zero"]), pfmt(a["q_wilcoxon_bh"]),
                 sp(b["median"]), ci2(b["ci95"]), "%d/%d/%d" % (b["n_up"], b["n_down"], b["n_zero"]), pfmt(b["q_wilcoxon_bh"])]
        L.append("| " + " | ".join(cells) + " |")
    L.append("")
    L.append("Note. Trend sample = countries whose 2014 record carried no break-in-series flag (BE, EL, FR, NL, NO excluded) and which were in the main sample in both years: D_GE4 n = 23, FAT n = 17. Change = 2024 share minus 2014 share, each share expressed as a percentage of the 12 classified injury types. CI = bootstrap 95% percentile interval (2,000 replicates, seed 20261225). BH q values are computed within the 12-type family from the two-sided Wilcoxon p values. Under the reported-total denominator the D_GE4 changes were +2.94 (INJ010), -0.20 (INJ050) and +0.13 (INJ120) points and the FAT changes +1.15, -2.70 and +5.16 points. Source: results_v02_addendum.json (trend_restricted_bflag).")
    return "\n".join(L)


E = []

# 1 header
E.append((
    "> **DRAFT v0.1 — Process Safety and Environmental Protection (Elsevier) internal review draft; author block and declarations to be finalised.** Prepared 2026-12-25 for round-012 candidate 1. Author-date citations, 8 tables, 5 figure legends, 3 PSEP self-citations. Descriptive ecological analysis; no causal claims.",
    "> **DRAFT v0.2 — internal review draft after the Gate B adversarial review of v0.1; target journal re-selection is recorded in 目标刊推荐.md; author block and declarations to be finalised.** Prepared 2026-12-25 for round-012 candidate 1. Author-date citations, 8 main tables plus Table 2B, 3B and 4B, 5 figure legends. Descriptive ecological analysis; no causal claims."
))

# 2 abstract
E.append((
    "Injury type profiles of occupational accidents across sectors and severity have not been described at country level in Europe. We analysed the Eurostat European Statistics on Accidents at Work table hsw_n2_07 (21 one-digit sectors, 31 countries, 2014 and 2024). Shares of 12 classified injury types used their sum as the main denominator, restricted to country-year-rows with an unspecified share of at most 20%. In 2024, the national main sample comprised 28 countries for non-fatal accidents with more than three days of absence (D_GE4) and 20 for fatal accidents (FAT). Wounds and superficial injuries led among D_GE4 accidents (median 41.81%) and multiple injuries among FAT (45.13%). Within the same country-year, the FAT minus D_GE4 difference was +44.75 percentage points for multiple injuries, +19.96 for concussion and internal injuries and -38.73 for wounds (20 pairs, p < 0.001). The pattern held across 11 sectors and in 2014. Between 2014 and 2024 no injury type changed significantly after multiplicity adjustment. Sector profiles differed: manufacturing had the highest D_GE4 wound share (46.45%), while public administration and education had higher dislocation and sprain shares. Fatal sector estimates rested on small counts. The injury type composition of recorded fatal and non-fatal accidents differs consistently across Europe.",
    "Injury type profiles of occupational accidents across sectors and severity have not been described at country level in Europe. We analysed the Eurostat European Statistics on Accidents at Work table hsw_n2_07 (21 one-digit sectors, 31 countries, 2014 and 2024). Shares of the 12 classified injury types used the 12-type sum and the reported total as co-primary denominators (unspecified share ≤20%). In 2024, 28 countries covered non-fatal accidents (D_GE4) and 20 fatal accidents (FAT). Wounds and superficial injuries led among D_GE4 accidents (median 41.81% of the 12 classified injury types; 39.93% of the reported total) and multiple injuries among FAT (45.13%; 41.25%). Within the same country-year, the FAT minus D_GE4 difference was +44.75 points for multiple injuries, +19.96 for concussion and internal injuries and -38.73 for wounds (20 pairs, p < 0.001; reported-total +38.76, +18.36 and -38.51). The wound difference was negative in all 11 sectors and the multiple-injury difference positive in seven (q < 0.05); 2014 differences had the same direction. No injury type changed significantly between 2014 and 2024 after multiplicity adjustment. Sector medians were descriptive and fatal sector estimates rested on small counts. The injury type composition of recorded fatal and non-fatal accidents differs consistently across Europe."
))

# 3 methods 2.1 denominators
E.append((
    "Two alternative denominators were examined: the sum of the 12 classified types plus OTH (s13), and the official reported total (TOTAL). Secondary indicators were the unspecified share (UNK divided by TOTAL), the coverage ratio (12-type sum divided by TOTAL) and the residual share (one minus the coverage ratio minus the unspecified share). Unless stated otherwise, shares describe the composition of recorded accidents of the relevant severity and are not percentages of all reported accidents, nor incidence rates: the data contain no employment denominator.",
    "Two further denominators were reported alongside: the sum of the 12 classified types plus OTH (s13), and the official reported total (TOTAL). The 12-type sum and the reported total were treated as co-primary denominators: national composition and paired differences are reported with the 12-type sum as the main denominator and repeated with the reported total as the common denominator that includes OTH and UNK in the denominator (Table 2B, Table 3B). Secondary indicators were the unspecified share (UNK divided by TOTAL), the coverage ratio (12-type sum divided by TOTAL) and the residual share (one minus the coverage ratio minus the unspecified share). Shares describe the composition of recorded accidents within the stated denominator and are not incidence rates: the data contain no employment denominator."
))

# 4 methods 2.2 trend sample
E.append((
    "The dataset covers 2014 to 2024 in other Eurostat tables, and the comparison years here are 2014 and 2024. A break-in-series flag (b) was present in 2014 for all sector and injury type cells in five countries (BE, EL, FR, NL and NO) and in none of the 2024 cells. The 2014 main sample includes the United Kingdom; the United Kingdom has no 2024 rows. Sensitivity analyses excluded the 2014 break-flagged countries and restricted comparisons to countries in the main sample in both years.",
    "The dataset covers 2014 to 2024 in other Eurostat tables, and the comparison years here are 2014 and 2024. A break-in-series flag (b) was present in 2014 for all sector and injury type cells in five countries (BE, EL, FR, NL and NO) and in none of the 2024 cells. The 2014 main sample includes the United Kingdom; the United Kingdom has no 2024 rows. Because the 2014 break-in-series flags and the missing 2024 United Kingdom data confound the time comparison, the primary 2014 to 2024 analysis was restricted to countries whose 2014 record carried no break-in-series flag and which were in the main sample in both years (23 countries for D_GE4 and 17 for FAT; Table 4B); the unrestricted common panel (27 and 19 countries; Table 4) is reported as a sensitivity analysis."
))

# 5 methods 2.3 S3
E.append((
    "S3, the 2014 to 2024 within-country paired change in the national main samples (D_GE4 and FAT);",
    "S3, the 2014 to 2024 within-country paired change in the national main samples (D_GE4 and FAT), estimated in the primary restricted trend sample (countries without a 2014 break-in-series flag in the main sample in both years) and repeated in the unrestricted common panel;"
))

# 6 methods 2.3 decision rule + sector fatal caution
E.append((
    "Significance was judged against the pre-specified primary outcomes and the q values.",
    "Significance was judged against the pre-specified primary outcomes and the q values. Given the small fatal counts in sector-level FAT cells (median 1 to 13.5 fatal accidents per country-year-sector), sector-level paired differences are reported descriptively and their q values are not interpreted as confirmatory evidence."
))

# 7 methods 2.4 addendum sentence
E.append((
    "Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1.",
    "The co-primary reported-total series and the restricted trend sample were computed from the same panel with the same estimators and seed (addendum_v02.py, results_v02_addendum.json). Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1."
))

# 8 results 3.2 2024 D_GE4 append
E.append((
    "the remaining types each had a median below 1%.",
    "the remaining types each had a median below 1%. With the reported total (TOTAL) as denominator, the 2024 D_GE4 median shares were 39.93% for INJ010, 24.55% for INJ030, 17.47% for INJ020, 2.80% for INJ050 and 1.38% for INJ120, the same ordering as with the 12-type sum (Table 2B)."
))

# 9 results 3.2 2024 FAT append
E.append((
    "the remaining types had a median of 0.00%.",
    "the remaining types had a median of 0.00%. With the reported total as denominator, the 2024 FAT median shares were 41.25% for INJ120, 22.59% for INJ050, 5.49% for INJ020, 4.19% for INJ080 and 3.15% for INJ010 (Table 2B)."
))

# 10 results 3.2 2014 append
E.append((
    "INJ080 7.14%, INJ020 6.25%, INJ060 2.63% and INJ010 2.62%.",
    "INJ080 7.14%, INJ020 6.25%, INJ060 2.63% and INJ010 2.62%. Under the reported-total denominator, the 2014 D_GE4 top three medians were 40.02% (INJ010), 24.42% (INJ030) and 15.12% (INJ020), and the 2014 FAT top three were 24.69% (INJ120), 23.93% (INJ050) and 5.56% (INJ080) (Table 2B)."
))

# 11 results 3.3 2024 paired append
E.append((
    "The remaining types had median differences of -1.12 to 0.00 points.",
    "The remaining types had median differences of -1.12 to 0.00 points. With the reported total as denominator, the 2024 paired differences were +38.76 points for INJ120 (CI 17.07–50.12; 17 positive, 1 negative, 2 equal; q = 0.0008), +18.36 for INJ050 (CI 12.90–23.51; 18 positive, 2 negative; q = 0.0009) and -38.51 for INJ010 (CI -43.56 to -27.13; 1 positive, 19 negative; q = 0.0006) (Table 3B)."
))

# 12 results 3.3 2014 paired append
E.append((
    "In 2014, INJ030 differed by -22.01 points, INJ020 by -11.09 and INJ080 by +7.14 points.",
    "In 2014, INJ030 differed by -22.01 points, INJ020 by -11.09 and INJ080 by +7.14 points. With the reported total as denominator, the 2014 paired differences were +24.27 points for INJ120 (CI 21.38–38.39), +21.39 for INJ050 (CI 11.47–27.91) and -32.60 for INJ010 (CI -41.16 to -24.53)."
))

# 13 results 3.4 rewrite (two paragraphs)
E.append((
    "Table 4 shows the within-country paired change from 2014 to 2024. For D_GE4 (27 countries in the main sample in both years), the median change in the wound share (INJ010) was +2.06 percentage points (Q1 -1.58; Q3 4.29; 17 increases and 10 decreases; bootstrap 95% CI -1.03 to 3.41; Wilcoxon p = 0.1184; BH q = 0.2950); for multiple injuries (INJ120) +0.22 points (Q1 -0.14; Q3 0.47; 16 increases, 8 decreases, 3 unchanged; CI 0.00–0.42; p = 0.1229; q = 0.2950); for concussion and internal injuries (INJ050) -0.66 points (Q1 -1.60; Q3 0.21; 8 increases, 19 decreases; CI -1.07 to -0.02; p = 0.1075; q = 0.2950); dislocations and sprains -0.60 points (p = 0.7186) and bone fractures +0.01 points (q = 0.6013). The only categories with unadjusted p below 0.05 were burns (INJ060, -0.20 points; p = 0.0068; q = 0.0816) and amputations (INJ040, -0.11 points; p = 0.0225; q = 0.1350).",
    "Table 4 shows the within-country paired change from 2014 to 2024 in the unrestricted common panel, and Table 4B shows the primary restricted trend sample that excludes countries whose 2014 record carried a break-in-series flag (23 countries for D_GE4 and 17 for FAT; the 2014 to 2024 restricted-sample figures were added after the Gate B review). For D_GE4 in the restricted trend sample (n = 23), the median change was +2.65 percentage points for the wound share (INJ010; 16 increases, 7 decreases; bootstrap 95% CI 0.33–4.73; Wilcoxon p = 0.0516; BH q = 0.2064), +0.13 points for multiple injuries (INJ120; 13 increases, 8 decreases; CI -0.07 to 0.33; p = 0.3219; q = 0.5355), -0.29 points for concussion and internal injuries (INJ050; 7 increases, 16 decreases; CI -1.07 to -0.02; p = 0.1070; q = 0.3210), -0.60 points for dislocations and sprains (p = 0.6265; q = 0.7518) and +0.01 points for bone fractures (q = 0.5721). No category had q < 0.05; the categories with unadjusted p below 0.05 were amputations (-0.19 points; p = 0.0480; q = 0.2064) and burns (-0.20 points; p = 0.0186; q = 0.2064)."
))
E.append((
    "For FAT (19 countries in the main sample in both years), the median change in the multiple-injury share (INJ120) was +5.97 percentage points (Q1 0.00; Q3 15.12; 12 increases, 4 decreases, 3 unchanged; CI 0.00–15.12; Wilcoxon p = 0.0340; BH q = 0.2040); in the wound share (INJ010) +1.17 points (Q1 0.00; Q3 3.10; 14 increases, 3 decreases, 2 unchanged; CI 0.03–3.10; p = 0.0552; q = 0.2208); and in the concussion and internal injury share (INJ050) -3.18 points (Q1 -9.94; Q3 3.38; 8 increases, 11 decreases; CI -8.59 to 3.38; p = 0.2684; q = 0.5326). Drowning and asphyxiation changed by -1.11 points (p = 0.0200; q = 0.2040). After Benjamini–Hochberg adjustment no category had q < 0.05 in either severity category, and the bootstrap intervals for the pre-specified changes included zero; the changes are therefore reported descriptively.",
    "For FAT in the restricted trend sample (n = 17), the median change was +6.48 percentage points for the multiple-injury share (INJ120; 11 increases, 4 decreases, 2 unchanged; CI 0.00–21.37; p = 0.0409; q = 0.1636), +1.17 points for the wound share (INJ010; 13 increases, 2 decreases, 2 unchanged; CI 0.03–3.10; p = 0.0268; q = 0.1636) and -3.35 points for the concussion and internal injury share (INJ050; 7 increases, 10 decreases; CI -9.94 to 3.88; p = 0.2011; q = 0.4826), with drowning and asphyxiation at -1.11 points (p = 0.0356; q = 0.1636). Under the reported-total denominator the restricted-sample changes were +2.94 (INJ010), -0.20 (INJ050) and +0.13 (INJ120) points for D_GE4 and +1.15, -2.70 and +5.16 points for FAT. In the unrestricted common panel (Table 4), for D_GE4 (27 countries) the median change in the wound share was +2.06 points (17 increases, 10 decreases; CI -1.03 to 3.41; p = 0.1184; q = 0.2950), with INJ050 -0.66 (8 increases, 19 decreases; p = 0.1075; q = 0.2950) and INJ120 +0.22 (CI 0.00–0.42; p = 0.1229; q = 0.2950); for FAT (19 countries), INJ120 changed by +5.97 points (12 increases, 4 decreases, 3 unchanged; CI 0.00–15.12; p = 0.0340; q = 0.2040), INJ010 by +1.17 (14 increases, 3 decreases, 2 unchanged; CI 0.03–3.10; p = 0.0552; q = 0.2208) and INJ050 by -3.18 (8 increases, 11 decreases; p = 0.2684; q = 0.5326). After Benjamini–Hochberg adjustment no category had q < 0.05 in either trend sample or severity category, and all 2014 to 2024 changes are reported descriptively only; the comparison is not interpreted as a temporal trend because of the break-in-series flags, the missing 2024 United Kingdom data and the change in reporting completeness over the period."
))

# 14 results 3.6 intro caution
E.append((
    "and the number of countries with fewer than 10 fatal accidents in the section ranged from 8/18 in F to 13/13 in I.",
    "and the number of countries with fewer than 10 fatal accidents in the section ranged from 8/18 in F to 14/15 in O. Because of these small counts, sector-level FAT medians and paired differences are reported descriptively and no formal sector comparison or ranking is performed."
))

# 15 results 3.6 wording (highest -> largest) + Wilson note
E.append((
    "In seven of the 11 sections multiple injuries (INJ120) had the highest median FAT share: H (transportation and storage) 58.33%, F (construction) 46.43%, G (wholesale and retail trade) 42.86%, E (water supply and waste management) 35.42%, C (manufacturing) 33.33%, N (administrative support) 25.00% and B (mining and quarrying) 16.67%. In A (agriculture, forestry and fishing) and I (accommodation and food service) concussion and internal injuries (INJ050) had the highest median shares (30.00% and 50.00%), and in M and O the median share of every type was 0.00% (n = 11 and 15). Concussion and internal injuries were also 27.78% in C and 25.00% in E; wounds and burns were 0.00% in all 11 sections.",
    "In seven of the 11 sections, multiple injuries (INJ120) had the largest median FAT share: H (transportation and storage) 58.33%, F (construction) 46.43%, G (wholesale and retail trade) 42.86%, E (water supply and waste management) 35.42%, C (manufacturing) 33.33%, N (administrative support) 25.00% and B (mining and quarrying) 16.67%. In A (agriculture, forestry and fishing) and I (accommodation and food service), concussion and internal injuries (INJ050) had the largest median shares (30.00% and 50.00%), and in M and O the median share of every type was 0.00% (n = 11 and 15). Concussion and internal injuries were also 27.78% in C and 25.00% in E; wounds and burns were 0.00% in all 11 sections. These medians rest on small fatal counts and carry wide country-level Wilson intervals (Section 3.7)."
))

# 16 results 3.6 P4 caveat
E.append((
    "and O -23.21 (n = 15; CI -43.75 to -18.56; 1/13; q = 0.0029).",
    "and O -23.21 (n = 15; CI -43.75 to -18.56; 1/13; q = 0.0029). Because of the small fatal counts, these sector-level q values are reported for completeness and are not treated as confirmatory evidence."
))

# 17 results 3.6 P5 caveat
E.append((
    "In A, the second-highest median type was INJ120 at 22.22% after INJ050 at 30.00%.",
    "In A, the second-highest median type was INJ120 at 22.22% after INJ050 at 30.00%. Sector-level fatal contrasts are reported descriptively given the small counts described above."
))

# 18 discussion paragraph 1
E.append((
    "This descriptive ecological analysis of Eurostat ESAW data for 31 European countries in 2014 and 2024 found that the injury type composition of recorded occupational accidents differed markedly by severity, consistently across countries, sectors and years. In 2024, wounds and superficial injuries accounted for the largest share of recorded non-fatal accidents with more than three days of absence (median 41.81%), whereas multiple injuries (45.13%) and concussion and internal injuries (24.68%) accounted for the largest shares of fatal accidents. Within the same country-year, the fatal multiple-injury share exceeded the non-fatal share by a median of 44.75 percentage points, the concussion and internal injury share by 19.96 points, and the wound share was 38.73 points lower (20 paired countries, p < 0.001). The same direction was present in 2014 (+38.34, +24.70 and -38.05 points; 25 pairs), and the INJ010 paired difference was negative in all 11 sectors in 2024 while the INJ120 paired difference was positive with q < 0.05 in seven of them.",
    "This descriptive ecological analysis of Eurostat ESAW data for 31 European countries in 2014 and 2024 found that the injury type composition of recorded occupational accidents differed by severity. With the 12 classified injury types as denominator, wounds and superficial injuries accounted for the largest share of recorded non-fatal accidents with more than three days of absence in 2024 (median 41.81%; 39.93% with the reported-total denominator), whereas multiple injuries (45.13%; 41.25%) and concussion and internal injuries (24.68%; 22.59%) accounted for the largest shares of fatal accidents. Within the same country-year, the fatal multiple-injury share exceeded the non-fatal share by a median of 44.75 percentage points with the 12-type denominator (38.76 points with the reported-total denominator), the concussion and internal injury share exceeded it by 19.96 (18.36) points, and the wound share was 38.73 (38.51) points lower (20 paired countries, p < 0.001). Similar differences were present in 2014 with both denominators (+38.34, +24.70 and -38.05 points; +24.27, +21.39 and -32.60 points; 25 pairs). Among the 11 sectors with at least 10 countries, the INJ010 paired difference was negative in all 11 and the INJ120 paired difference was positive with q < 0.05 in seven; these sector estimates rest on small fatal counts and are not interpreted as confirmatory evidence."
))

# 19 discussion paragraph 2 tail + denominator/process-safety sentences
E.append((
    "They extend the EU-level statement of the official statistics product (Eurostat, 2025) by adding the country-level distribution, the within-country paired contrast, and its consistency across sectors and years.",
    "They extend the EU-level statement of the official statistics product (Eurostat, 2025) by adding the country-level distribution and the within-country paired contrast, with the reported-total denominator reported alongside as a check on the effect of the unspecified share. The reported-total denominator places the other and unspecified categories in the denominator and lowers every share, most clearly for fatal accidents where the unspecified share is higher (for example, the 2014 fatal INJ120 median falls from 38.46% to 24.69%); the direction and significance of the paired differences were unchanged, but the level of each share must be read together with its denominator. The analysis did not include the ESAW event variables (deviation, contact mode, working environment) or chemical and process-safety exposure variables; linking injury type profiles to those variables requires the corresponding tables and is left to future work."
))

# 20 discussion paragraph 3 sector rewrite
E.append((
    "At sector level, the injury type composition varied with the activity. In non-fatal accidents, wounds led in most sections, with the highest median shares in manufacturing (46.45%) and wholesale and retail trade (45.62%), while dislocations, sprains and strains led in public administration (37.42%), arts and recreation (39.52%), health and social work (34.03%), education (31.83%) and household activities (36.63%). Burns and scalds were elevated in accommodation and food service (10.99%) and electricity (4.04%). Several sections had small differences between the top two types and were treated as ties; for three of them (H, J and S) the point-leading type changed when the unspecified-share threshold was not applied, which shows how sensitive leading-type labels can be to reporting completeness. For fatal accidents, multiple injuries led in seven of the 11 sections with at least 10 countries, with the highest median share in transportation and storage (58.33%), construction (46.43%) and wholesale and retail trade (42.86%); yet sector fatal counts were small (median 1 to 13.5 fatal accidents per country-year-sector) and the sector FAT estimates are subject to high sampling uncertainty. The within-country paired differences by sector were consistent for INJ010 (negative in all 11 sections) but less uniform for INJ120 (zero or near-zero in accommodation, professional activities and public administration), which may reflect differences in event patterns or in coding practice. These estimates are descriptive and do not isolate mechanisms.",
    "At sector level, the injury type composition varied with the activity. In non-fatal accidents, wounds had the largest median share in 16 sections (for example 46.45% in manufacturing, 45.62% in wholesale and retail trade and 29.84% in other services), while dislocations, sprains and strains had the largest median share in five sections (for example 37.42% in public administration, 39.52% in arts and recreation, 34.03% in health and social work, 31.83% in education and 36.63% in household activities). Burns and scalds were elevated in accommodation and food service (10.99%) and electricity (4.04%). Several sections had small differences between the top two types and were treated as ties; for three of them (H, J and S) the point-leading type changed when the unspecified-share threshold was not applied, which shows how sensitive leading-type labels can be to reporting completeness. No formal sector comparison or ranking was performed, and sector medians carry no interval for between-sector differences. For fatal accidents, multiple injuries had the largest median share in seven of the 11 sections with at least 10 countries (for example 58.33% in transportation and storage, 46.43% in construction and 42.86% in wholesale and retail trade); however, sector fatal counts were small (median 1 to 13.5 fatal accidents per country-year-sector and 8 of 18 to 14 of 15 countries with fewer than 10 fatal accidents in a section) and the sector FAT estimates are unstable. The within-country paired differences by sector were consistent for INJ010 (negative in all 11 sections) but less uniform for INJ120 (zero or near-zero in accommodation, professional activities and public administration), which may reflect differences in event patterns or in coding practice. These estimates are descriptive and do not isolate mechanisms."
))

# 21 discussion paragraph 4 trend rewrite
E.append((
    "Between 2014 and 2024, the national composition changed only modestly. The median wound share among D_GE4 accidents rose by 2.06 percentage points (17 countries increasing, 10 decreasing) and the median multiple-injury share among fatal accidents rose by 5.97 points (12 increasing, 4 decreasing, 3 unchanged), but no injury type had a Benjamini–Hochberg q below 0.05 and the bootstrap confidence intervals of the pre-specified changes included zero. The fatal multiple-injury change was accompanied by a reduction in the fatal concussion and internal injury share (-3.18 points) and in drowning and asphyxiation (-1.11 points), so the composition of fatal accidents may have shifted within severe types rather than changed overall; these shifts did not persist after multiplicity control. Several features of the data caution against a substantive interpretation: the country set changed (the United Kingdom has no 2024 data), 2014 carried break-in-series flags in five countries, and reporting completeness improved for some countries. When the break-flagged countries were excluded, the D_GE4 change in the wound share was +2.65 points and the fatal changes were +1.17, -3.35 and +6.48 points (INJ010, INJ050, INJ120), similar to the main estimates.",
    "Between 2014 and 2024, the national composition changed little. In the primary restricted trend sample (countries without a 2014 break-in-series flag and in the main sample in both years; 23 countries for D_GE4 and 17 for FAT), no injury type had a Benjamini–Hochberg q below 0.05: the median wound share among D_GE4 accidents changed by +2.65 percentage points (16 countries increasing, 7 decreasing; q = 0.2064), the D_GE4 multiple-injury share by +0.13 points and the D_GE4 concussion and internal injury share by -0.29 points, while the fatal changes were +6.48 points for multiple injuries (INJ120), -3.35 for concussion and internal injuries (INJ050) and +1.17 for wounds (INJ010) (all q > 0.16). Under the reported-total denominator the restricted-sample changes were +2.94/-0.20/+0.13 points (INJ010/INJ050/INJ120) for D_GE4 and +1.15/-2.70/+5.16 points for FAT. The unrestricted common panel gave similar estimates (+2.06, -0.66 and +0.22 points for D_GE4; +5.97, -3.18 and +1.17 points for FAT), and the categories with unadjusted p below 0.05 there (burns and amputations in D_GE4) did not have q below 0.05. Several features of the data caution against a substantive interpretation of any change: the country set changed (the United Kingdom has no 2024 data), 2014 carried break-in-series flags in five countries, and reporting completeness improved for some countries. The 2014 to 2024 changes are therefore reported descriptively only, and no temporal trend is claimed."
))

# 22 reporting completeness paragraph wording + threshold-only limitation
E.append((
    "The main analysis therefore used the 12-type sum as the main denominator and restricted the main sample to an unspecified share of at most 20%, with thresholds of 10% and 5% examined in sensitivity analyses; paired differences were stable across denominators and thresholds. The EU27 aggregate cannot be compared directly with country medians: its INJ010 share in 2024 D_GE4 was 30.71% versus a country median of 41.81%, reflecting population weighting and the country composition of the reporting pool.",
    "The main analysis therefore used the 12-type sum as the main denominator, with the reported total reported alongside as a co-primary denominator, and restricted the main sample to an unspecified share of at most 20%, with thresholds of 10% and 5% examined in sensitivity analyses; paired differences were stable across denominators and thresholds. Reporting quality was handled only by this threshold and the 10% and 5% sensitivity thresholds; reporting differences below the threshold, differences in coding practice and changes in national recording systems were not modelled, so residual bias in the country medians cannot be excluded. The EU27 aggregate cannot be compared directly with country medians: its INJ010 share in 2024 D_GE4 was 30.71% versus a country median of 41.81%, reflecting population weighting and the country composition of the reporting pool."
))

# 23 discussion safety-engineering uses rewrite
E.append((
    "For safety engineering and occupational safety management, the results point to three uses of injury type statistics. First, injury type composition complements event-based variables (deviation, contact mode, working environment) and body-part variables: multiple injuries and concussion and internal injuries are concentrated among fatal accidents and indicate event profiles that deserve priority in prevention and in inspection targeting, particularly in transportation and storage, construction, wholesale and retail trade and manufacturing. Second, sector-specific profiles provide a benchmark for comparing national and sector accident data and for identifying sectors where non-fatal injury types (for example burns in accommodation or dislocations in public administration and health) dominate. Third, the reporting completeness indicators (unspecified share, coverage ratio, break flags) should accompany any use of these shares for target setting or trend monitoring, because excluding them changes country medians, sector rankings and temporal comparisons. This fits the broader call for evidence-based accident prevention (Wang et al., 2022) and for explicit causal models when accidents are used for prevention (Fu et al., 2020); accident frequency models (Attwood et al., 2006) also require the same alignment of denominators and reporting quality.",
    "For safety engineering and occupational safety management, the results point to three uses of injury type statistics. First, injury type composition complements event-based variables (deviation, contact mode, working environment) and body-part variables: the higher fatal shares of multiple injuries and concussion and internal injuries and the lower fatal share of wounds describe which types of harm are over-represented among recorded fatal accidents, without identifying causes or assigning priority to events. Second, sector-specific profiles provide a benchmark for comparing national and sector accident data, for example burns in accommodation and electricity or dislocations and sprains in public administration and health. Third, the reporting completeness indicators (unspecified share, coverage ratio, break flags) should accompany any use of these shares for target setting or trend monitoring, because excluding them changes country medians, sector rankings and temporal comparisons. This fits the broader call for evidence-based accident prevention (Wang et al., 2022) and for explicit causal models when accidents are used for prevention (Fu et al., 2020); accident frequency models (Attwood et al., 2006) also require the same alignment of denominators and reporting quality. Linking injury type composition to process-safety variables such as chemical exposure, loss of containment or major-hazard scenarios was outside the scope of this aggregate table and requires linked accident records."
))

# 24 limitations rewrite
E.append((
    "This study has several limitations. It is an ecological analysis of published aggregate statistics and cannot estimate individual-level risk, occupational exposure or causal effects. Shares describe the composition of recorded accidents, not incidence or risk, because counts have no employment denominator and fatal and non-fatal definitions differ (death within one year versus more than three calendar days of absence). The injury type variable contains 12 classified categories plus other and no information, and the specification of 'multiple injuries' may be coded differently across countries; the reliability of ESAW variable coding has been questioned (Molinero-Ruiz et al., 2015). The main sample excludes country-years with more than 20% unspecified type shares, and the FAT main sample includes only 20 countries in 2024, with sector FAT estimates resting on small counts and 11 sections. The 2014 baseline carries break-in-series flags in five countries, the United Kingdom has no 2024 data, and the country set and reporting practice changed over the period. The analysis was not publicly registered; the dated analysis plan is provided as supplementary material. No information on reporting-system quality, employment structure, exposure or accident mechanism was included, and no causal interpretation is made.",
    "This study has several limitations. It is an ecological analysis of published aggregate statistics and cannot estimate individual-level risk, occupational exposure or causal effects. Shares describe the composition of recorded accidents within the stated denominator, not incidence or risk, because counts have no employment denominator and fatal and non-fatal definitions differ (death within one year versus more than three calendar days of absence). The 12-type shares and the reported-total shares are not interchangeable: the reported-total denominator includes the other and unspecified categories and lowers the level of every share, most clearly for fatal accidents, and comparisons across studies should match denominators. The injury type variable contains 12 classified categories plus other and no information, and the specification of 'multiple injuries' may be coded differently across countries; the reliability of ESAW variable coding has been questioned (Molinero-Ruiz et al., 2015). The main sample excludes country-years with more than 20% unspecified type shares; reporting quality was treated only by this threshold and by the 10% and 5% sensitivity thresholds and was not modelled, so residual bias from reporting differences below the threshold cannot be excluded. The FAT main sample includes only 20 countries in 2024, and sector FAT estimates rest on small counts (median 1 to 13.5 fatal accidents per country-year-sector; up to 14 of 15 countries with fewer than 10 fatal accidents in a section) and on 11 sections; no formal sector comparison or ranking was performed. The 2014 baseline carries break-in-series flags in five countries, the United Kingdom has no 2024 data, and the country set and reporting practice changed over the period; the primary trend analysis therefore excluded the break-flagged countries and is reported descriptively only. The analysis was not publicly registered; the dated analysis plan is provided as supplementary material. No information on reporting-system quality, employment structure, exposure or accident mechanism was included, and no causal interpretation is made."
))

# 25 conclusions rewrite
E.append((
    "Across 31 European countries in 2014 and 2024, the injury type composition of recorded occupational accidents differed consistently by severity: non-fatal accidents with more than three days of absence were dominated by wounds and superficial injuries (median 41.81% in 2024), whereas fatal accidents were dominated by multiple injuries (45.13%) and concussion and internal injuries (24.68%). Within the same country-year, fatal accidents had a higher multiple-injury share by a median of 44.75 percentage points and a lower wound share by 38.73 points in 2024, with the same direction in 2014 and across sectors. Sector profiles differed, with wounds leading in most sections and dislocations, sprains and strains leading in public administration, education, health and social work, arts and recreation and household activities; fatal sector estimates rested on small counts. Between 2014 and 2024 no injury type changed significantly after multiplicity adjustment. Comparisons of injury type composition should report the unspecified share, the chosen denominator, excluded country-years, small fatal counts and break-in-series flags.",
    "Across 31 European countries in 2014 and 2024, the injury type composition of recorded occupational accidents differed by severity on both denominators: with the 12 classified injury types as denominator, non-fatal accidents with more than three days of absence were dominated by wounds and superficial injuries (median 41.81% in 2024; 39.93% with the reported-total denominator), whereas fatal accidents were dominated by multiple injuries (45.13%; 41.25%) and concussion and internal injuries (24.68%; 22.59%). Within the same country-year, fatal accidents had a higher multiple-injury share by a median of 44.75 percentage points (38.76 with the reported-total denominator) and a lower wound share by 38.73 (38.51) points in 2024, with the same direction in 2014 on both denominators and across 11 sectors for the wound share. Sector profiles differed, with wounds leading the median in 16 of 21 sections and dislocations, sprains and strains in five; fatal sector estimates rested on small counts and were not interpreted. Between 2014 and 2024 no injury type changed significantly after multiplicity adjustment in the trend sample excluding break-flagged countries. Comparisons of injury type composition should report the denominator, the unspecified share, excluded country-years, small fatal counts and break-in-series flags."
))

# 26 tables 2B/3B/4B insertion after the corresponding source notes
NOTE2 = "Note. Shares use the sum of 12 classified injury types as denominator. Bootstrap CIs are country-cluster percentile intervals (2,000 replicates, seed 20261225). Category codes: INJ010 wounds and superficial injuries; INJ020 bone fractures; INJ030 dislocations, sprains and strains; INJ040 traumatic amputations; INJ050 concussion and internal injuries; INJ060 burns, scalds and frostbite; INJ070 poisonings and infections; INJ080 drowning and asphyxiation; INJ090 effects of sound, vibration and pressure; INJ100 effects of temperature extremes, light and radiation; INJ110 shocks, fright, violence, aggression, threat, presence; INJ120 multiple injuries."
E.append((NOTE2, NOTE2 + "\n\n" + build_table_2b()))

NOTE3 = "Note. Within-country-year difference = FAT share minus D_GE4 share, each share expressed as a percentage of the 12 classified injury types. Positive values indicate a higher share among fatal than non-fatal accidents. P1 (2024 INJ120), P2 (2024 INJ050) and P3 (2024 INJ010) are pre-specified primary outcomes; S1 is the 2014 repeat. p values are two-sided. Benjamini–Hochberg q values are computed within the 12-type family from the Wilcoxon p values. The sign-flip permutation test used 20,000 permutations (seed 20261225); the permutation p for the median is shown."
E.append((NOTE3, NOTE3 + "\n\n" + build_table_3b()))

NOTE4 = "Note. Change = 2024 share minus 2014 share in percentage points, each share expressed as a percentage of the 12 classified injury types. S3 = pre-specified 2014 to 2024 paired change. p values are two-sided. Benjamini–Hochberg q values are computed within the 12-type family from the Wilcoxon p values."
E.append((NOTE4, NOTE4 + "\n\n" + build_table_4b()))

# 27 table 8 note
E.append((
    "Note. pp = percentage points. Main analysis uses the 12 classified injury types as denominator and UNK ≤20% main sample. Paired differences are median FAT minus D_GE4 (or 2024 minus 2014 for changes). CI = bootstrap 95% percentile interval (2,000 replicates, seed 20261225). The S11 row order for FAT is INJ010, INJ050 and INJ120; 2024 FAT EU27 INJ050 is 28.65% and INJ120 is 32.83%.",
    "Note. pp = percentage points. Main analysis uses the 12 classified injury types as denominator and UNK ≤20% main sample. Paired differences are median FAT minus D_GE4 (or 2024 minus 2014 for changes). CI = bootstrap 95% percentile interval (2,000 replicates, seed 20261225). Co-primary reported-total denominator series are given in Tables 2B and 3B, and the restricted trend sample in Table 4B. The S11 row order for FAT is INJ010, INJ050 and INJ120; 2024 FAT EU27 INJ050 is 28.65% and INJ120 is 32.83%."
))

# 28 figure 2 legend: mention Table 2B
E.append((
    "**Figure 2.** National injury type composition in the 2024 and 2014 main samples. Median and interquartile range of the shares of the 12 classified injury types for D_GE4 and FAT, with the 12-type sum as denominator. Source data: Figure2_source.csv.",
    "**Figure 2.** National injury type composition in the 2024 and 2014 main samples. Median and interquartile range of the shares of the 12 classified injury types for D_GE4 and FAT, with the 12-type sum as denominator (reported-total denominator results in Table 2B). Source data: Figure2_source.csv."
))

# 29 figure 3 legend: mention Table 3B
E.append((
    "**Figure 3.** Within-country-year FAT minus D_GE4 differences in injury type shares, 2024 and 2014. Median difference with bootstrap 95% confidence interval for each injury type; positive values indicate a higher share among fatal than non-fatal accidents. Source data: Figure3_source.csv.",
    "**Figure 3.** Within-country-year FAT minus D_GE4 differences in injury type shares, 2024 and 2014. Median difference with bootstrap 95% confidence interval for each injury type, with the 12-type sum as denominator (reported-total denominator results in Table 3B); positive values indicate a higher share among fatal than non-fatal accidents. Source data: Figure3_source.csv."
))


def main():
    text = SRC.read_text(encoding="utf-8")
    log = []
    fails = 0
    for i, (old, new) in enumerate(E, 1):
        n = text.count(old)
        ok = (n == 1)
        if not ok:
            fails += 1
        else:
            text = text.replace(old, new)
        log.append({"edit": i, "old_prefix": old[:60], "occurrences": n, "ok": ok})
    out = {"n_edits": len(E), "failures": fails, "edits": log}
    CHECK.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    if fails:
        for l in log:
            if not l["ok"]:
                print("FAILED", l["edit"], l["occurrences"], l["old_prefix"])
        raise SystemExit(1)
    DST.write_text(text, encoding="utf-8")
    print("OK edits=%d chars=%d lines=%d" % (len(E), len(text), len(text.splitlines())))


if __name__ == "__main__":
    main()
