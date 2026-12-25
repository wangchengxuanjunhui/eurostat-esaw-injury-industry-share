# -*- coding: utf-8 -*-
"""round-012 候选 1 · 阶段 3 v0.2 补充计算（门 B v0.1 回应）。

离线只读阶段 2 `injury_industry_panel.csv` 与 `results_stage2.json`，
复用阶段 2 `analysis.py` 的统计函数，补算三类结果并断言与阶段 2 已落盘数值一致：
  A. 官方上报总数分母（TOTAL）下 2014/2024 国家主样本 12 类伤害中位份额（主分母 s12 并列对照）
  B. TOTAL 分母下 2014/2024 同国同年 FAT 减 D_GE4 配对差（12 类）
  C. 2014 至 2024 同国配对变化的主趋势样本（剔除 2014 断序列旗标国家、且两年均在主样本；D_GE4 / FAT）
     —— 回应门 B P0-4，并给出 TOTAL 分母与无限定的共同面板作对照

输出 `results_v02_addendum.json`；不改阶段 2 数据与结果、不改稿件与台账，不联网。
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAGE2 = HERE.parent / "阶段2-Eurostat伤害类型行业"
sys.path.insert(0, str(STAGE2))
import analysis as A  # noqa: E402

OUT = HERE / "results_v02_addendum.json"
S2 = json.loads((STAGE2 / "results_stage2.json").read_text(encoding="utf-8"))


def main():
    rows = A.load_panel()
    checks = []

    def ok(cond, name):
        checks.append([name, bool(cond)])
        if not cond:
            raise AssertionError("FAILED: " + name)

    out = {"meta": {"round": "round-012", "candidate": "hsw_n2_07", "seed": A.SEED,
                    "B": A.B, "source_panel": str(STAGE2 / "injury_industry_panel.csv"),
                    "purpose": "v0.2 addendum: TOTAL-denominator composition and paired differences; "
                               "restricted trend sample excluding 2014 break-flagged countries"}}

    # ---------------- A. TOTAL 分母国家主样本构成 ----------------
    comp = {}
    for year in (2014, 2024):
        for sev in A.SEVS:
            rs = A.main_rows(rows, year, sev)
            rec = {}
            for den in ("s12", "total"):
                cs = A.comp_stats(rs, sev, den, with_ci=(den == "total"), cats=A.CATS)
                rec[den] = {c: {k: cs[c][k] for k in ("n", "median", "q1", "q3")} for c in A.CATS}
                if den == "total":
                    rec[den]["n_countries"] = cs["n_countries"]
                    rec[den]["n_country_years"] = cs["n_country_years"]
                    rec[den]["ranked_by_median"] = cs["ranked"]
            comp["%s_%s" % (year, sev)] = rec
    out["composition_by_denominator"] = comp

    # 与阶段 2 对照断言
    for year in (2014, 2024):
        for sev in A.SEVS:
            key = "%s_%s" % (year, sev)
            s2c = S2["composition_%s" % year][sev]
            for c in A.CATS:
                ok(abs(comp[key]["s12"][c]["median"] - s2c[c]["median"]) < 1e-9,
                   "s12 median matches stage2 %s %s %s" % (key, c, "median"))
            s2den = S2["sensitivity"]["denominator"]["composition_key_medians"][key]
            for c in A.KEY5:
                ok(abs(comp[key]["total"][c]["median"] - s2den["total_key_medians"][c]) < 1e-9,
                   "TOTAL median matches stage2 %s %s" % (key, c))
            ok(comp[key]["total"]["n_countries"] == len(s2c["countries"]),
               "TOTAL n_countries matches stage2 %s" % key)

    # ---------------- B. TOTAL 分母同国配对差 ----------------
    paired = {}
    for year in (2014, 2024):
        rb = A.main_rows(rows, year, "D_GE4")
        rc = A.main_rows(rows, year, "FAT")
        ps = A.paired_stats(rb, rc, "D_GE4", "FAT", "total", with_tests=True, with_ci=True, seed=A.SEED)
        rec = {"n_pairs": ps["n_pairs"]}
        for c in A.CATS:
            rec[c] = {k: ps[c][k] for k in ("n", "median", "q1", "q3", "n_pos", "n_neg", "n_zero",
                                            "ci95", "wilcoxon", "q_wilcoxon_bh")}
        paired[str(year)] = rec
    out["paired_total_denominator"] = paired

    for year in (2014, 2024):
        s2p = S2["sensitivity"]["denominator"]["paired_key"][str(year)]["total"]
        for c in A.KEY3:
            ok(abs(paired[str(year)][c]["median"] - s2p[c]["median"]) < 1e-9,
               "TOTAL paired %s %s median matches stage2" % (year, c))
    ok(paired["2024"]["n_pairs"] == 20 and paired["2014"]["n_pairs"] == 25,
       "TOTAL paired n 20 / 25")

    # ---------------- C. 主趋势样本（剔除 2014 b 旗标；两年均在主样本） ----------------
    trend = {}
    for sev in A.SEVS:
        r14 = [r for r in A.main_rows(rows, 2014, sev) if r["cy_flag_b_" + A.TAG[sev]] == 0]
        r24 = A.main_rows(rows, 2024, sev)
        for den in ("s12", "total"):
            ps = A.paired_stats(r14, r24, sev, sev, den, with_tests=True, with_ci=True, seed=A.SEED)
            rec = {"n_pairs": ps["n_pairs"], "countries": ps["countries"]
                   if den == "s12" else None}
            for c in A.CATS:
                rec[c] = {k: ps[c][k] for k in ("n", "median", "q1", "q3", "n_up", "n_down", "n_zero",
                                                "ci95", "wilcoxon", "q_wilcoxon_bh")}
            trend["%s_%s" % (sev, den)] = rec

    out["trend_restricted_bflag"] = trend

    # 与阶段 2 b 旗标剔除敏感性对照
    b = S2["sensitivity"]["b_flag_2014_exclusion"]
    for sev in ("D_GE4", "FAT"):
        rec = trend["%s_s12" % sev]
        s2b = b["change_%s_excl_b" % sev]
        ok(rec["n_pairs"] == s2b["n_pairs"], "restricted trend n matches stage2 %s" % sev)
        for c in A.KEY5:
            ok(abs(rec[c]["median"] - s2b["by_cat"][c]["median"]) < 1e-9,
               "restricted trend median matches stage2 %s %s" % (sev, c))

    # 无限定共同面板参考（阶段 2 change_2014_2024）
    out["trend_unrestricted_common_panel"] = {
        sev: {"n_pairs": S2["change_2014_2024"][sev]["n_pairs"],
              **{c: {k: S2["change_2014_2024"][sev][c][k] for k in
                     ("median", "q1", "q3", "n_up", "n_down", "n_zero", "ci95", "q_wilcoxon_bh")}
                 for c in A.CATS}}
        for sev in A.SEVS}

    out["assertions"] = {"n_checks": len(checks), "violations": [c for c in checks if not c[1]],
                         "checks": checks}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    # 控制台摘要（供人工核对）
    def p(x):
        return None if x is None else round(x * 100, 2)

    print("checks:", len(checks), "violations:", len(out["assertions"]["violations"]))
    for key in ("2024_D_GE4", "2024_FAT", "2014_D_GE4", "2014_FAT"):
        t = comp[key]["total"]
        s = comp[key]["s12"]
        print(key, "n=", comp[key]["total"]["n_countries"],
              "s12 INJ010/INJ050/INJ120 =", p(s["INJ010"]["median"]), p(s["INJ050"]["median"]), p(s["INJ120"]["median"]),
              "| TOTAL INJ010/INJ050/INJ120 =", p(t["INJ010"]["median"]), p(t["INJ050"]["median"]), p(t["INJ120"]["median"]))
    for y in ("2024", "2014"):
        r = paired[y]
        print("paired TOTAL", y, "n=", r["n_pairs"],
              "INJ120", p(r["INJ120"]["median"]), r["INJ120"]["ci95"], "q=", r["INJ120"]["q_wilcoxon_bh"],
              "INJ050", p(r["INJ050"]["median"]), "INJ010", p(r["INJ010"]["median"]))
    for sev in ("D_GE4", "FAT"):
        r = trend["%s_s12" % sev]
        print("trend restricted", sev, "n=", r["n_pairs"],
              "INJ010", p(r["INJ010"]["median"]), "INJ050", p(r["INJ050"]["median"]),
              "INJ120", p(r["INJ120"]["median"]),
              "q=", r["INJ010"]["q_wilcoxon_bh"], r["INJ050"]["q_wilcoxon_bh"], r["INJ120"]["q_wilcoxon_bh"])
        rt = trend["%s_total" % sev]
        print("   TOTAL denom", "INJ010", p(rt["INJ010"]["median"]), "INJ050", p(rt["INJ050"]["median"]),
              "INJ120", p(rt["INJ120"]["median"]))


if __name__ == "__main__":
    main()
