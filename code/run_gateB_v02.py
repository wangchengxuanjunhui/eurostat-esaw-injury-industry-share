# -*- coding: utf-8 -*-
"""Gate B re-review of the v0.2 manuscript (round-012 candidate 1, Eurostat ESAW injury
type composition across sectors and severity, hsw_n2_07). Main reviewer: deepseek-v4-pro
with the full v0.2 manuscript, the v0.1 gate B items and a verified revision summary.
Key read at runtime, never logged."""
import json
import os
import re
import sys
import urllib.request

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STAGE3 = os.path.join(BASE, "论文流水线", "阶段3-Eurostat伤害类型行业")
MS = os.path.join(STAGE3, "Manuscript_draft_v0.2.md")

PROMPT_HEAD = """You are an adversarial peer reviewer for a safety-science and occupational safety journal. \
The re-selected target journal is China Safety Science and Technology (中国安全生产科学技术; 北大核心 + CSCD + 中国科技核心, \
scope: safety science and engineering, occupational health and protection, accident statistics and safety management). \
You previously reviewed v0.1 of this manuscript when it was aimed at Process Safety and Environmental Protection (Elsevier) \
and recommended Reject (before submission), mainly because the study is occupational injury epidemiology and does not fit \
PSEP's process/chemical/environmental engineering scope. After your review the authors withdrew PSEP as target, re-selected \
a safety-science occupational safety core journal, and revised the manuscript to v0.2. You are now re-reviewing v0.2. \
Be concrete, terse, and evidence-grounded; do not invent literature or numbers. English only.

The manuscript is a descriptive ecological analysis of the injury type composition of recorded non-fatal \
(>3 days absence, D_GE4) and fatal (FAT) occupational accidents across 21 NACE one-digit economic sectors in \
31 European countries, 2014 and 2024, using the Eurostat ESAW table hsw_n2_07. The 12 classified injury types use \
two co-primary denominators in v0.2: the sum of the 12 classified types (s12) and the reported total (TOTAL); the \
unspecified injury type share (UNK/TOTAL) must be at most 20% for the main sample, with 10% and 5% as sensitivities. \
All shares are composition shares of recorded accidents, not incidence or risk (no employment denominator). Injury type \
is distinct from body part and from event variables (deviation, contact mode, working environment); several companion \
ESAW analyses are under review elsewhere. The English text is an internal working draft; the Chinese submission manuscript \
will be derived from it for the re-selected Chinese core journal (8-9 A4 pages, main tables and figures compressed, \
remaining tables as supplementary material).

PRIOR REVIEW OF v0.1 (items to check one by one):
P0-1: PSEP scope mismatch: the paper is occupational injury epidemiology without process/chemical/environmental engineering content; reframe or submit to an occupational health and safety journal.
P0-2: Main denominator must be labelled honestly: shares of the 12 classified types are not shares of all recorded accidents; report the reported TOTAL (or complete-case) denominator as a co-primary denominator.
P0-3: Sector-level fatal estimates are over-interpreted (median 1 to 13.5 fatal accidents per country-year-sector, many cells 0% or 100%); sector-level q < 0.05 should not be treated as robust evidence.
P0-4: The temporal comparison is confounded by 2014 break-in-series flags in five countries and the 2024 absence of the UK; the primary trend analysis should exclude flagged countries or use the common panel as primary.
P1-1: Abstract and Discussion overstate sector reproducibility ("the pattern held across 11 sectors" is inconsistent with INJ120 being significant in only 7 sectors).
P1-2: Sector ranking claims (e.g. manufacturing had the highest wound share) have no uncertainty or formal between-sector comparison.
P1-3: Injury types are not linked to process-safety variables (deviation, contact mode, chemical agents or major-hazard scenarios).
P1-4: Unadjusted temporal changes with q > 0.05 are still discussed as possible change and must be downgraded to description.
P1-5: Missingness and reporting quality are only thresholded, not modelled.
P2-1: Promote the direct comparison with the official Eurostat EU aggregate / Statistics Explained product and the plain national table to a main result.
P2-2: Add employment or exposure denominators for selected sectors, or state clearly why incidence cannot be estimated.
P2-3: Explain the coding of multiple injuries and whether national coding differences materially affect paired differences.
P2-4: Tighten the use of the 3 PSEP self-citations unless they directly inform analysis or conclusions.

AUTHOR REVISION SUMMARY (v0.1 -> v0.2), verified against the manuscript and incremental scripts:
- v0.2 is the current manuscript: 643 lines, 96,009 characters, 11 tables (8 main tables plus Table 2B, 3B and 4B), 5 figure legends, 20 references, 199-word abstract. v0.1 is preserved unchanged.
- P0-1: PSEP was withdrawn and the target journal re-selection is recorded in 目标刊推荐.md: first choice China Safety Science and Technology (safety science and engineering plus occupational health and accident statistics; scope evidence documented item by item), backups China Safety Science Journal and Journal of Safety and Environment, English fallbacks IAOEH and JOMT. The v0.2 header records the target journal re-selection. The manuscript body remains an English working draft for data checking; the Chinese submission manuscript will be prepared next.
- P0-2: The 12-type sum (s12) and the reported total (TOTAL) are now co-primary denominators. Section 2.1 was rewritten; Table 2B gives 2014/2024 by D_GE4/FAT median shares for all 12 types under s12 and TOTAL (2024 D_GE4 INJ010 39.93% TOTAL vs 41.81% s12; 2024 FAT INJ120 41.25% TOTAL vs 45.13% s12); Table 3B gives TOTAL-denominator 2024 paired differences (INJ120 +38.76 pp, CI 17.07-50.12, q = 0.0008; INJ050 +18.36; INJ010 -38.51; 2014 +24.27 / +21.39 / -32.60). Abstract, Sections 3.2, 3.3, 4 and 5 label both denominators, and Limitations states the two denominators are not interchangeable.
- P0-3: Sector-level fatal estimates were downgraded: Section 2.3 decision rule states that sector FAT counts are small and sector q values are descriptive, not robust evidence; Section 3.6 adds small-count caveats and uses "largest" rather than "highest"; Section 4 deleted "deserve priority in prevention and in inspection targeting" and sector-priority wording, and adds "No formal sector comparison or ranking was performed"; the Abstract and Conclusions state that fatal sector estimates rested on small counts.
- P0-4: The primary trend sample now excludes countries whose 2014 record carried a break-in-series flag and requires main-sample status in both years (D_GE4 n = 23, FAT n = 17): D_GE4 INJ010 change +2.65 pp (q = 0.2064), FAT INJ120 +6.48 pp (q = 0.1636). The unrestricted common panel (27 / 19) remains as a sensitivity in Table 4. New Table 4B reports the restricted trend sample for all 12 types with CI and BH q plus the TOTAL-denominator changes (+2.94 / -0.20 / +0.13 and +1.15 / -2.70 / +5.16). Section 2.2, 2.3 (S3), 2.4, 3.4, Table 4B, Section 4 trend paragraph, Section 5 and Limitations were synchronised; no temporal trend is claimed.
- P1-1: Abstract and Section 4 now state that the wound difference was negative in all 11 sectors and the multiple-injury difference was positive with q < 0.05 in seven; 2014 differences had the same direction; sector FAT estimates rest on small counts and are not interpreted as confirmatory evidence.
- P1-2: The sector ranking sentence was removed from the Abstract; Section 3.6 uses "largest"; Section 4 states that no formal sector comparison or ranking was performed and that sector medians carry no interval for between-sector differences; Limitations was synchronised.
- P1-3: Section 4 adds that ESAW event variables (deviation, contact mode, working environment) and chemical/process-safety exposure variables were not included, that linkage requires the corresponding tables, and that it is left for subsequent work.
- P1-4: Section 4 deleted the sentence suggesting changes within severe types; all temporal changes are descriptive and no temporal trend is claimed; Section 3.4 states explicitly that D_GE4 INJ010 bootstrap CI excludes 0 but BH q = 0.2064 is not a significant change.
- P1-5: Section 4 and Limitations state that reporting quality was handled only by the 20% main threshold and the 10% and 5% sensitivity thresholds, was not modelled, and that residual bias from reporting and coding differences below the threshold cannot be excluded.
- P2-1: The EU27 comparison was not promoted to a main table; Section 3.8 and Section 4 give the same-denominator comparison (EU27 2024 D_GE4 INJ010 30.71% vs country median 41.81%); whether to promote it will be decided when the Chinese submission layout is prepared.
- P2-2: No employment denominator exists; Sections 2.1, 4 and 5 state that the analysis describes composition only, and no incidence estimates were added.
- P2-3: Limitations retains the note that "multiple injuries" coding may differ between countries (Molinero-Ruiz et al., 2015).
- P2-4: The target journal changed to a Chinese core journal; the 20 references stay unchanged in this English working draft, and the 3 PSEP self-citations will be replaced by 2-3 verified self-citations from the new journal when the Chinese manuscript is prepared.
- Additional factual correction: v0.1 Section 3.6 stated that the number of countries with fewer than 10 fatal accidents ranged "8/18 in F to 13/13 in I"; recomputed from results_stage2.json, it is 8/18 in F to 14/15 in O. v0.2 Section 3.6, Section 4 and Limitations were corrected. Abstract length changed from 200 to 199 words.
- Gate evidence: make_v02.py 32 unique replacements 0 failures; addendum_v02.py 91 assertions 0 failures; check_numbers_v02.py FAILS 0; writing_check passed; gate_text FAIL 0 / WARN 0; writing-gate PASS (AI rate 58.3 low); paper_quality_gate PASS 100/100.

INSTRUCTIONS FOR THE RE-REVIEW:
1. For each prior item P0-1 to P0-4, P1-1 to P1-5 and P2-1 to P2-4, state whether it is resolved in v0.2: Yes / Partially / No, with a short evidence-based reason. Do not accept an item at face value; check the manuscript text.
2. Then answer the FOUR gate questions explicitly, each in 2-4 sentences:
   1. Contribution in one sentence: is it supported by the evidence actually shown?
   2. How much stronger is it than the simplest reasonable benchmark (e.g. a plain table of national injury-type shares by severity, or the official Eurostat EU aggregate / Statistics Explained product), and does the main analysis contain the appropriate comparison?
   3. Do the conclusions exceed what the evidence supports (especially any causal, policy, "first", or "prevention priority" claim)?
   4. Would the re-selected target journal (safety science / occupational safety core journal, China Safety Science and Technology) send it for review / accept its scope, and what would reviewers demand? Consider that the paper is a descriptive ecological analysis of European administrative accident statistics and that the Chinese manuscript will be compressed to 8-9 pages with main tables and figures, remaining tables as supplementary material.
3. Then list any NEW problems introduced in v0.2 as P0 / P1 / P2, each item tight. If there is no P0, say so explicitly. Do not relitigate items that are already resolved unless the v0.2 text introduces a new inconsistency.
4. Finally give: Verdict = Accept / Minor revision / Major revision / Reject (before submission), and the top 3 concrete fixes (or state that no further mandatory fix is needed).

Keep the whole answer under 1300 words. Required structure:
## Prior item check
## Answers to four gate questions
## New items (P0 / P1 / P2)
## Verdict
## Top 3 fixes

--- MANUSCRIPT (v0.2) ---
"""


def main():
    ms = open(MS, encoding="utf-8").read()
    prompt = PROMPT_HEAD + ms
    ppath = os.path.join(STAGE3, "gateB_v02_prompt.txt")
    open(ppath, "w", encoding="utf-8").write(prompt)
    key = ""
    cred = os.path.expanduser("~/.dsh/.credentials.yaml")
    if os.path.exists(cred):
        s = open(cred, encoding="utf-8").read()
        m = re.search(r"DEEPSEEK_API_KEY:\s*(\S+)", s)
        if m:
            key = m.group(1).strip().strip('"').strip("'")
    if not key:
        key = os.environ.get("DEEPSEEK_API_KEY", "")
    if not key:
        print("missing DEEPSEEK_API_KEY")
        return 2
    body = {
        "model": "deepseek-v4-pro",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2,
        "max_tokens": 24000,
    }
    req = urllib.request.Request(
        "https://api.deepseek.com/chat/completions",
        data=json.dumps(body).encode("utf-8"),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=900) as r:
            d = json.load(r)
        text = d["choices"][0]["message"]["content"]
        out = os.path.join(STAGE3, "gateB_v02_raw_reply.txt")
        open(out, "w", encoding="utf-8").write(text)
        print("OK", len(text), "chars ->", out)
        print("usage:", d.get("usage"))
        print("finish:", d["choices"][0].get("finish_reason"))
        meta = {
            "model": "deepseek-v4-pro",
            "prompt_chars": len(prompt),
            "reply_chars": len(text),
            "usage": d.get("usage"),
            "finish_reason": d["choices"][0].get("finish_reason"),
        }
        open(os.path.join(STAGE3, "gateB_v02_meta.json"), "w", encoding="utf-8").write(
            json.dumps(meta, ensure_ascii=False, indent=2)
        )
    except Exception as e:
        print("FAIL", repr(e)[:500])
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
