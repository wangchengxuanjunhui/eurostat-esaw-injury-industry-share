# -*- coding: utf-8 -*-
"""Gate B adversarial self-review for round-012 candidate 1 (Eurostat ESAW injury type
composition across sectors and severity, hsw_n2_07), manuscript v0.1.
Calls deepseek-v4-pro with the full v0.1 manuscript and the four mandatory gate
questions; saves prompt, reply and usage metadata. Key read at runtime, never logged."""
import json
import os
import re
import sys
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(BASE))
STAGE3 = os.path.join(ROOT, "论文流水线", "阶段3-Eurostat伤害类型行业")
MS = os.path.join(STAGE3, "Manuscript_draft_v0.1.md")

PROMPT_HEAD = """You are an adversarial peer reviewer for Process Safety and Environmental Protection (Elsevier, SCI(E), chemical/process/safety/environmental engineering). \
Review the manuscript below as if you were a critical referee seeing it for the first time. \
Be concrete, terse, and evidence-grounded; do not invent literature or numbers. English only.

The manuscript is a descriptive ecological analysis of the injury type composition of recorded non-fatal \
(>3 days absence, D_GE4) and fatal (FAT) occupational accidents across 21 NACE one-digit economic sectors in \
31 European countries, 2014 and 2024, using the Eurostat ESAW table hsw_n2_07. The main denominator is the sum \
of the 12 classified injury types, restricted to country-year (or country-year-sector) rows with an unspecified \
injury type share (UNK/TOTAL) of at most 20%; alternative denominators (12 types plus OTH; reported TOTAL) are \
sensitivity analyses. All shares are composition shares of recorded accidents, not incidence or risk (no \
employment denominator). Injury type (INJ) is distinct from body part, working environment, deviation and \
contact mode, and several companion ESAW analyses are under review elsewhere; the manuscript is intended for \
single-anonymized review at PSEP.

Answer the FOUR gate questions explicitly, each in 2-4 sentences:
1. Contribution in one sentence: is it supported by the evidence actually shown?
2. How much stronger is it than the simplest reasonable benchmark (e.g. a plain table of national injury-type shares by severity, or the official Eurostat EU aggregate/Statistics Explained product), and does the main analysis contain the appropriate comparison?
3. Do the conclusions exceed what the evidence supports (especially any causal, policy, "first", or "prevention priority" claim)?
4. Would Process Safety and Environmental Protection send it for review / accept its scope, and what would reviewers demand? Consider that PSEP is a process/chemical safety and environmental engineering journal and the paper is an occupational injury epidemiology study.

Then list problems as P0 (must fix before submission), P1 (should fix), P2 (nice to have), each item tight.
Finally give: Verdict = Accept / Minor revision / Major revision / Reject (before submission), and the top 3 concrete fixes.

Keep the whole answer under 1200 words. Structure:
## Verdict
## Answers to four gate questions
## P0 / P1 / P2 items
## Top 3 fixes

--- MANUSCRIPT (v0.1) ---
"""


def main():
    ms = open(MS, encoding="utf-8").read()
    prompt = PROMPT_HEAD + ms
    ppath = os.path.join(STAGE3, "gateB_prompt.txt")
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
        out = os.path.join(STAGE3, "gateB_raw_reply.txt")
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
        open(os.path.join(STAGE3, "gateB_meta.json"), "w", encoding="utf-8").write(
            json.dumps(meta, ensure_ascii=False, indent=2)
        )
    except Exception as e:
        print("FAIL", repr(e)[:500])
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
