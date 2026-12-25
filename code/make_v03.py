# -*- coding: utf-8 -*-
"""Build Manuscript_draft_v0.3.md from v0.2 with assertion-checked light revisions.

Round-012 candidate 1: v0.3 addresses the Gate B re-review items in 对抗自审_v02.md
(P1-new-1, P1-new-2, P2-new-1) plus an explicit positioning of the EU27_2020
benchmark (old P2-1) and nominal/descriptive labelling in results.
Writes make_v03_check.json (replacement log).
"""
import json, os

S3 = os.path.dirname(os.path.abspath(__file__))
src_path = os.path.join(S3, "Manuscript_draft_v0.2.md")
out_path = os.path.join(S3, "Manuscript_draft_v0.3.md")
t = open(src_path, encoding="utf-8").read()
log = []


def rep(old, new, tag):
    global t
    c = t.count(old)
    if c != 1:
        raise AssertionError(f"[{tag}] expected 1 occurrence, found {c}: {old[:90]}")
    t = t.replace(old, new)
    log.append(tag)


# ---- Header + footer version stamp ----
rep("> **DRAFT v0.2 — internal review draft after the Gate B adversarial review of v0.1; target journal re-selection is recorded in 目标刊推荐.md; author block and declarations to be finalised.** Prepared 2026-12-25 for round-012 candidate 1. Author-date citations, 8 main tables plus Table 2B, 3B and 4B, 5 figure legends. Descriptive ecological analysis; no causal claims.",
    "> **DRAFT v0.3 — internal review draft after the Gate B re-review of v0.2 (minor revision); target journal re-selection is recorded in 目标刊推荐.md; author block and declarations to be finalised.** Prepared 2026-12-25 for round-012 candidate 1. Author-date citations, 8 main tables plus Table 2B, 3B and 4B, 5 figure legends. Descriptive ecological analysis; no causal claims.",
    "header_v03")

rep("*Internal working draft. Numbers traceable to `阶段2-Eurostat伤害类型行业/results_stage2.json` and `injury_industry_panel.csv`; see Numbers_traceability.md and check_numbers_v01.py.*",
    "*Internal working draft v0.3. Numbers traceable to `阶段2-Eurostat伤害类型行业/results_stage2.json`, `injury_industry_panel.csv` and `results_v02_addendum.json`; see Numbers_traceability.md, check_numbers_v03.py and 门禁核验_v0.3.md.*",
    "footer_v03")

# ---- P1-new-1: nominal/descriptive labelling in abstract and discussion ----
rep("The wound difference was negative in all 11 sectors and the multiple-injury difference positive in seven (q < 0.05); 2014 differences had the same direction.",
    "The wound difference was negative in all 11 sectors and the multiple-injury difference positive in seven (nominal q < 0.05; descriptive); 2014 differences had the same direction.",
    "P1new1_abstract_nominal")

rep("The injury type composition of recorded fatal and non-fatal accidents differs consistently across Europe.",
    "Injury type composition differed consistently by severity across Europe.",
    "abstract_final_sentence_shortened")

rep("the INJ120 paired difference was positive with q < 0.05 in seven; these sector estimates rest on small fatal counts and are not interpreted as confirmatory evidence.",
    "the INJ120 paired difference was positive with nominal q < 0.05 in seven (descriptive); these sector estimates rest on small fatal counts and are not interpreted as confirmatory evidence.",
    "P1new1_discussion_nominal")

rep("For P5 (INJ120 paired difference), positive median differences with q < 0.05 were found in H",
    "For P5 (INJ120 paired difference), positive median differences with nominal q < 0.05 were found in H",
    "P1new1_s36_nominal")

# ---- P1-new-2: remove ranking-style highest/lowest from section 3.5 ----
rep("among these, the median share was highest in C (manufacturing) 46.45%, G (wholesale and retail trade) 45.62%, I (accommodation and food service) 43.84% and U 42.39%, and lowest in S (other services) 29.84% and J (information and communication) 30.77%.",
    "among these sections, the observed country-median share was largest in C (manufacturing) 46.45%, G (wholesale and retail trade) 45.62%, I (accommodation and food service) 43.84% and U 42.39%, and smallest in S (other services) 29.84% and J (information and communication) 30.77%. These extremes are descriptive observations, and no formal between-section comparison was performed.",
    "P1new2_s35_observed_largest_smallest")

rep("Burns, scalds and frostbite (INJ060) were highest in I (10.99%) and D (4.04%); concussion and internal injuries (INJ050) were highest in P (4.07%), Q (3.85%), S (3.74%), H (3.62%), A (3.10%) and R (2.90%).",
    "Burns, scalds and frostbite (INJ060) had the largest observed country medians in I (10.99%) and D (4.04%); concussion and internal injuries (INJ050) had the largest observed country medians in P (4.07%), Q (3.85%), S (3.74%), H (3.62%), A (3.10%) and R (2.90%). These values and those in the preceding paragraph are descriptive observations, and no formal between-section comparison or ranking was performed.",
    "P1new2_s35_observed_largest_inj060_inj050")

rep("Leading type is the type with the highest country median.",
    "Leading type is the type with the largest country median.",
    "P1new2_table5_note")

# ---- P2-1: explicit positioning of the EU27_2020 external benchmark ----
rep("In 2014 the EU27 shares were 32.18% (INJ010), 28.67% (INJ030), 19.92% (INJ050) and 0.83% (INJ120) for D_GE4, and 6.80%, 0.77%, 30.13% and 29.19% for FAT.",
    "In 2014 the EU27 shares were 32.18% (INJ010), 28.67% (INJ030), 19.92% (INJ050) and 0.83% (INJ120) for D_GE4, and 6.80%, 0.77%, 30.13% and 29.19% for FAT. The EU27_2020 aggregate is a population-weighted total of the reporting countries rather than a country-level observation and is not an analysis unit of the country-level design; it is therefore reported as an external same-denominator benchmark (Table 8, S11) beside the country-level main tables rather than as a co-equal main-table row.",
    "P2-1_s38_eu27_positioning")

rep("The S11 row order for FAT is INJ010, INJ050 and INJ120; 2024 FAT EU27 INJ050 is 28.65% and INJ120 is 32.83%.",
    "The S11 row order for FAT is INJ010, INJ050 and INJ120; 2024 FAT EU27 INJ050 is 28.65% and INJ120 is 32.83%. The EU27_2020 row is an external population-weighted benchmark on the same 12-type denominator and is not an analysis unit of the country-level paired design.",
    "P2-1_table8_note")

# ---- P2-new-1: China applicability and transferability paragraph ----
china = ("These results were derived from the European ESAW framework, and their transferability to China requires caution. "
         "Work-safety accident statistics and occupational injury reporting in China are organised under legal, administrative and classification rules that differ from ESAW, with different injury-type categories, reporting thresholds and sector coverage, so the shares reported here cannot be treated as estimates for Chinese workplaces. "
         "An industry-by-injury-type cross-tabulation comparable to hsw_n2_07, with an explicit unspecified category, was not identified for China in this study. "
         "Application to China would first require mapping the national injury classification onto the 12 ESAW categories and aligning the reporting denominator and the exclusion rules. "
         "The transferable elements are procedural: stating the denominator explicitly, reporting the unspecified share and the excluded units, separating true zeros from non-reporting, and making severity contrasts within the same reporting unit. "
         "Applied to Chinese accident statistics, these elements would make injury-type composition comparable across sectors and over time once the classification and denominator rules are fixed.")

rep("\n\nThis study has several limitations. It is an ecological analysis",
    "\n\n" + china + "\n\nThis study has several limitations. It is an ecological analysis",
    "P2new1_china_applicability_paragraph")

open(out_path, "w", encoding="utf-8", newline="\n").write(t)
json.dump({"source": "Manuscript_draft_v0.2.md", "output": "Manuscript_draft_v0.3.md",
           "replacements": len(log), "log": log, "status": "ok"},
          open(os.path.join(S3, "make_v03_check.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print("OK", len(log), "replacements")
for x in log:
    print(" -", x)
