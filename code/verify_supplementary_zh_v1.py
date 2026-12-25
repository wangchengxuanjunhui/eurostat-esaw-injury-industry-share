# -*- coding: utf-8 -*-
"""独立校验 round-012 候选 1 中文投稿稿 v1 补充材料（S1 至 S8 与补充图 S1 至 S2）。

只读阶段 2 results_stage2.json / injury_industry_panel.csv / 分析计划.md、
阶段 3 results_v02_addendum.json、results_supp_s4_unrestricted_total.json、
figures/ 与 补充材料/ 下生成文件。逐项断言：
  1) 文件清单与哈希（补充图为原图逐字节拷贝）
  2) S1 逐国数值与样本流计数
  3) S2 全部12类4个中位与四分位
  4) S3 离散度与Wilson汇总
  5) S4 s12 与 TOTAL 双分母（TOTAL 从面板复算比对落盘 JSON）
  6) S5 15项敏感性关键值
  7) S6 21行业×12类中位
  8) S7 11行业计数与12类中位
  9) S8 与阶段2分析计划正文一致
 10) 写作纪律（分号0、破折号0、省略号0、AI腔0）
输出 verify_supplementary_zh_v1.json 与 _out.txt。
"""
import csv
import hashlib
import json
import sys
from pathlib import Path

S3 = Path(__file__).resolve().parent
PL = S3.parent
S2 = PL / "阶段2-Eurostat伤害类型行业"
OUT = S3 / "补充材料"
sys.path.insert(0, str(S2))
import analysis as A  # noqa: E402

D = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
ADD = json.loads((S3 / "results_v02_addendum.json").read_text(encoding="utf-8"))
S4T = json.loads((S3 / "results_supp_s4_unrestricted_total.json").read_text(encoding="utf-8"))
CATS = A.CATS
CHECKS = []
FAILS = []


def ok(cond, name):
    CHECKS.append([name, bool(cond)])
    if not cond:
        FAILS.append(name)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def pct(x, nd=2):
    v = round(x * 100.0, nd)
    if abs(v) < 0.5 * 10 ** (-nd):
        v = 0.0
    return f"{v:.{nd}f}"


def spct(x, nd=2):
    v = round(x * 100.0, nd)
    if abs(v) < 0.5 * 10 ** (-nd):
        v = 0.0
    if v > 0:
        return "+" + f"{v:.{nd}f}"
    if v < 0:
        return "−" + f"{abs(v):.{nd}f}"
    return f"{0.0:.{nd}f}"


def qr(q1, q3):
    return f"{pct(q1)}–{pct(q3)}"


def qs(q1, q3):
    return f"{spct(q1)}–{spct(q3)}"


def ci(ci95):
    return f"{spct(ci95[0])}至{spct(ci95[1])}"


def pstr(p):
    return "<0.0001" if p < 0.0001 else f"{p:.4f}"


def qstr(q):
    return "<0.0001" if q < 0.0001 else f"{q:.4f}"


CN = ["INJ010", "INJ020", "INJ030", "INJ040", "INJ050", "INJ060",
      "INJ070", "INJ080", "INJ090", "INJ100", "INJ110", "INJ120"]

# 1. 文件清单
expected = [
    "补充表S1_2024年国家主样本名单与排除情况.md",
    "补充表S2_2014年国家层面伤害类型构成中位份额与TOTAL分母对照.md",
    "补充表S3_2024年国家间离散度与FAT国家层Wilson区间汇总.md",
    "补充表S4_无限定共同面板2014至2024年配对变化.md",
    "补充表S5_敏感性分析汇总.md",
    "补充表S6_2024年行业层D_GE4全部12类中位份额.md",
    "补充表S7_2024年行业层FAT全部12类中位份额与致死计数.md",
    "补充表S8_带日期分析计划_2026-12-25.md",
    "补充图注.md",
    "补充材料清单.md",
    "补充图S1_行业层FAT构成与行业配对差.tif",
    "补充图S1_行业层FAT构成与行业配对差.png",
    "补充图S2_2014与2024年样本流与报告完整度.tif",
    "补充图S2_2014与2024年样本流与报告完整度.png",
]
for fn in expected:
    ok((OUT / fn).exists(), "file exists: " + fn)

T = {fn: (OUT / fn).read_text(encoding="utf-8") for fn in expected if fn.endswith(".md")}
lines = {fn: T[fn].splitlines() for fn in T}

# 2. S1
s1_lines = lines["补充表S1_2024年国家主样本名单与排除情况.md"]
with open(S2 / "injury_industry_panel.csv", encoding="utf-8-sig") as f:
    panel = list(csv.DictReader(f))
for r in panel:
    for k in list(r):
        if k in A.INT_FIELDS:
            r[k] = int(r[k]) if r[k] != "" else None
        elif k not in A.STR_FIELDS:
            r[k] = float(r[k]) if r[k] != "" else None
r24 = sorted([r for r in panel if r["year"] == 2024 and r["nace"] == "TOTAL" and r["has_data"] == 1],
             key=lambda x: x["geo"])
ok(len(r24) == 30, "S1 verifier panel rows 30")
s1_rows = [ln for ln in s1_lines if ln.startswith("| ") and ln.split("|")[1].strip() in {r["geo"] for r in r24}]
# 两个面板共 60 行
ok(len(s1_rows) == 60, "S1 has 60 country rows (30+30)")
for r in r24:
    for sev, tag in (("ge4", "D_GE4"), ("fat", "FAT")):
        pref = f"| {r['geo']} | {int(round(r['t_' + sev]))} | {int(round(r['unk_' + sev]))} | {pct(r['nsp_' + sev])} |"
        ok(pref in T["补充表S1_2024年国家主样本名单与排除情况.md"],
           f"S1 row values {r['geo']} {tag}")
ok("| IE | 29 | 29 | 100.00 | 否 | 否 | — | — | — | — | 无效（12类合计为0，全部为UNK） |" in T["补充表S1_2024年国家主样本名单与排除情况.md"],
   "S1 IE FAT invalid row")
ok("| LU | 4 | 0 | 0.00 | 否 | 否 | — | — | — | — | 无效（12类合计为0，全部为OTH） |" in T["补充表S1_2024年国家主样本名单与排除情况.md"],
   "S1 LU FAT invalid row")
ok("| LV | 25 | 5 | 20.00 | 是 | 是 | 否 | 否 | 是 | 是 | — |" in T["补充表S1_2024年国家主样本名单与排除情况.md"],
   "S1 LV FAT boundary <=20% in main")
ok("有数据30国，有效30国，主样本28国，UNK不超过10%为26国，UNK不超过5%为25国" in T["补充表S1_2024年国家主样本名单与排除情况.md"],
   "S1 D_GE4 summary counts")
ok("有数据30国，有效28国，主样本20国，UNK不超过10%为19国，UNK不超过5%为14国，致死至少20起为15国，致死至少10起为17国" in T["补充表S1_2024年国家主样本名单与排除情况.md"],
   "S1 FAT summary counts")
ok("英国（UK）2024年无数据" in T["补充表S1_2024年国家主样本名单与排除情况.md"], "S1 UK note")

# 3. S2
comp = ADD["composition_by_denominator"]
s2txt = T["补充表S2_2014年国家层面伤害类型构成中位份额与TOTAL分母对照.md"]
ok(s2txt.count("| INJ") == 12, "S2 12 category rows")
for c in CATS:
    g12, gt = comp["2014_D_GE4"]["s12"][c], comp["2014_D_GE4"]["total"][c]
    f12, ft = comp["2014_FAT"]["s12"][c], comp["2014_FAT"]["total"][c]
    row = (f"| {c} | {CN[0] if c == 'INJ010' else ''}" if False else f"| {c} |")
    ok(f"| {c} | " in s2txt, f"S2 code {c}")
    ok(f"{pct(g12['median'])}（{qr(g12['q1'], g12['q3'])}）" in s2txt, f"S2 D_GE4 s12 {c}")
    ok(f"{pct(gt['median'])}（{qr(gt['q1'], gt['q3'])}）" in s2txt, f"S2 D_GE4 TOTAL {c}")
    ok(f"{pct(f12['median'])}（{qr(f12['q1'], f12['q3'])}）" in s2txt, f"S2 FAT s12 {c}")
    ok(f"{pct(ft['median'])}（{qr(ft['q1'], ft['q3'])}）" in s2txt, f"S2 FAT TOTAL {c}")
ok("D_GE4 s12中位（Q1–Q3）" in s2txt and "FAT TOTAL中位（Q1–Q3）" in s2txt, "S2 header")

# 4. S3
s3txt = T["补充表S3_2024年国家间离散度与FAT国家层Wilson区间汇总.md"]
for key in ("2024_D_GE4", "2024_FAT"):
    rec = D["dispersion"][key]
    for c in CATS:
        v = rec[c]
        seg = (f"| {c} | {A.CN[c]} | {v['n']} | {pct(v['median'])} | {qr(v['q1'], v['q3'])} | "
               f"{pct(v['iqr_pp'])} | {pct(v['min'])}（{v['min_geo']}） | "
               f"{pct(v['max'])}（{v['max_geo']}） | {pct(v['range_pp'])} |")
        # S3 使用正文中文伤害名，按代码+数值核对
        vals = (f"| {pct(v['median'])} | {qr(v['q1'], v['q3'])} | {pct(v['iqr_pp'])} | "
                f"{pct(v['min'])}（{v['min_geo']}） | {pct(v['max'])}（{v['max_geo']}） | {pct(v['range_pp'])} |")
        ok(f"| {c} | " in s3txt and vals in s3txt, f"S3 {key} {c}")
ws = D["wilson_2024_fat_summary"]
for c in CATS:
    v = ws[c]
    ok(f"| {c} | " in s3txt and f"| {pct(v['lo_median'])} | {pct(v['hi_median'])} | {v['n']} |" in s3txt,
       f"S3 Wilson {c}")
ok("44.10" in s3txt and "64.23" in s3txt, "S3 Wilson headline values")

# 5. S4
s4txt = T["补充表S4_无限定共同面板2014至2024年配对变化.md"]
# 独立复算 TOTAL
rows = A.load_panel()
for sev in ("D_GE4", "FAT"):
    r14 = A.main_rows(rows, 2014, sev)
    r24 = A.main_rows(rows, 2024, sev)
    ps_t = A.paired_stats(r14, r24, sev, sev, "total", with_tests=True, with_ci=True, seed=A.SEED)
    ps_s = A.paired_stats(r14, r24, sev, sev, "s12", with_tests=True, with_ci=True, seed=A.SEED)
    ok(ps_t["n_pairs"] == S4T["trend_unrestricted_common_panel_TOTAL"][sev]["n_pairs"], f"S4 saved n {sev}")
    for c in CATS:
        ok(abs(ps_t[c]["median"] - S4T["trend_unrestricted_common_panel_TOTAL"][sev][c]["median"]) < 1e-12,
           f"S4 saved TOTAL median {sev} {c}")
        # s12 from stage2
        v = D["change_2014_2024"][sev][c]
        seg = (f"| {c} | " in s4txt and
               f"| {spct(v['median'])} | {qs(v['q1'], v['q3'])} | {ci(v['ci95'])} | "
               f"{v['n_up']}/{v['n_down']}/{v['n_zero']} | {pstr(v['wilcoxon']['p_two_sided'])} | "
               f"{qstr(v['q_wilcoxon_bh'])} |" in s4txt)
        ok(seg, f"S4 s12 row {sev} {c}")
        t = ps_t[c]
        segt = (f"| {spct(t['median'])} | {qs(t['q1'], t['q3'])} | {ci(t['ci95'])} | "
                f"{t['n_up']}/{t['n_down']}/{t['n_zero']} | {pstr(t['wilcoxon']['p_two_sided'])} | "
                f"{qstr(t['q_wilcoxon_bh'])} |" in s4txt)
        ok(segt, f"S4 TOTAL row {sev} {c}")
        # s12 and TOTAL are in different panels; check counts of rows
    ok(s4txt.count("| " + c + " | ") >= 4, f"S4 {c} appears in panels")
rest = ADD["trend_restricted_bflag"]
for c in CATS:
    for sev in ("D_GE4", "FAT"):
        v = rest[sev + "_total"][c]
        ok(f"{spct(v['median'])} | {ci(v['ci95'])}" in s4txt, f"S4 Panel E {sev} {c}")
ok("D_GE4 27国，FAT 19国" in s4txt, "S4 header n note")
ok("主趋势样本指2014年无断序列旗标且两年均入主样本的国家，D_GE4 n=23，FAT n=17" in s4txt, "S4 panel E n")

# 6. S5
s5txt = T["补充表S5_敏感性分析汇总.md"]
s5_rows = [ln for ln in s5txt.splitlines() if ln.startswith("| S") and ln.split("|")[1].strip().startswith("S")]
ok(len(s5_rows) == 15, "S5 has 15 sensitivity rows")
for needle in ["+39.15", "+19.04", "−38.32", "+29.30", "+22.90", "−32.99",
               "+38.76", "+18.36", "−38.51", "+24.27", "+21.39", "−32.60",
               "n=26/19", "41.88", "43.59", "+43.06", "+20.72", "−38.12",
               "n=25/14", "41.86", "48.19", "+46.65", "+18.96", "−32.92",
               "n=15", "+46.44", "+19.19", "−33.28", "n=21", "+38.34", "+28.28", "−34.86",
               "n=17", "n=22", "+39.74", "+26.49", "−36.45",
               "n=22", "+39.76", "+24.61", "−39.76", "+2.65", "−3.35", "+6.48",
               "n=27", "3.45%", "25.00%", "+43.06至+46.44", "−39.35至−38.12",
               "2.86", "0.06", "16.67", "14.44%至44.23%", "+37.68", "+18.69至+54.39",
               "+20.36", "−33.12", "+30.00", "+20.51", "−31.68",
               "30.71%", "27.61%", "21.31%", "1.01%", "8.35%", "28.65%", "32.83%",
               "16/21", "+46.61", "−39.46"]:
    ok(needle in s5txt, f"S5 key value {needle}")

# 7. S6
s6txt = T["补充表S6_2024年行业层D_GE4全部12类中位份额.md"]
ind24 = D["industry_D_GE4"]["2024"]
ok(s6txt.count("\n| ") == 21 + 1, "S6 21 sector rows (plus header)")
for sec in sorted(ind24):
    rec = ind24[sec]
    vals = " | ".join(pct(rec["cats"][c]["median"]) for c in CATS)
    ok(f"| {sec} | " in s6txt and f"| {rec['n']} | {vals} |" in s6txt, f"S6 {sec} row")

# 8. S7
s7txt = T["补充表S7_2024年行业层FAT全部12类中位份额与致死计数.md"]
indf = D["industry_FAT"]["2024"]
ok(s7txt.count("\n| ") == 11 + 1, "S7 11 sector rows (plus header)")
for sec in sorted(indf):
    rec = indf[sec]
    vals = " | ".join(pct(rec["cats"][c]["median"]) for c in CATS)
    ok(f"| {sec} | " in s7txt and
       f"| {rec['n']} | {rec['count_median']:.1f} | {rec['lt10']} | {rec['lt20']} | {vals} |" in s7txt,
       f"S7 {sec} row")

# 9. S8
plan = (S2 / "分析计划.md").read_text(encoding="utf-8").splitlines()
s8_lines = lines["补充表S8_带日期分析计划_2026-12-25.md"]
ok(s8_lines[0] == "# 补充表S8 带日期分析计划（2026-12-25）", "S8 heading")
ok("**Supplementary Table S8** Dated analysis plan (December 25, 2026)" in s8_lines, "S8 English heading")
ok("## 1. 研究问题与定位" in s8_lines, "S8 contains section 1 heading")
idx1 = s8_lines.index("## 1. 研究问题与定位")
ok(s8_lines[idx1:] == plan[4:], "S8 body identical to 分析计划.md from section 1")

# 10. 图与图注
src_fig = S3 / "figures"
for dst, src in [("补充图S1_行业层FAT构成与行业配对差.tif", "Figure5_sector_FAT_and_paired.tif"),
                 ("补充图S1_行业层FAT构成与行业配对差.png", "Figure5_sector_FAT_and_paired.png"),
                 ("补充图S2_2014与2024年样本流与报告完整度.tif", "Figure1_sample_flow.tif"),
                 ("补充图S2_2014与2024年样本流与报告完整度.png", "Figure1_sample_flow.png")]:
    ok(sha256(OUT / dst) == sha256(src_fig / src), f"figure hash matches source {dst}")
capt = T["补充图注.md"]
for needle in ["补充图S1", "Supplementary Figure S1", "Figure5_source.csv",
               "补充图S2", "Supplementary Figure S2", "Figure1_source.csv"]:
    ok(needle in capt, f"caption contains {needle}")

# 11. 清单
idx = T["补充材料清单.md"]
for i in range(1, 9):
    ok(f"补充表S{i}" in idx, f"index lists S{i}")
ok("补充图S1" in idx and "补充图S2" in idx, "index lists figures")

# 12. 写作纪律
for fn, txt in T.items():
    ok("；" not in txt, "no semicolon: " + fn)
    ok("——" not in txt, "no dash: " + fn)
    ok("……" not in txt, "no ellipsis: " + fn)
    ok(not any(w in txt for w in ["赋能", "抓手", "闭环", "范式", "深度融合", "值得注意的是", "综上所述", "某种意义上", "不难发现", "众所周知", "具有重要意义", "提供了新思路", "广阔的应用前景"]),
       "no AI words: " + fn)

rep = {"n_checks": len(CHECKS), "n_failures": len(FAILS), "failures": FAILS,
       "checks": CHECKS,
       "files": {fn: {"bytes": (OUT / fn).stat().st_size, "sha256": sha256(OUT / fn)} for fn in expected}}
(S3 / "verify_supplementary_zh_v1.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
out_txt = f"checks={len(CHECKS)} failures={len(FAILS)}\n" + ("\n".join(FAILS) if FAILS else "ALL PASS") + "\n"
(S3 / "verify_supplementary_zh_v1_out.txt").write_text(out_txt, encoding="utf-8")
print(out_txt)
sys.exit(1 if FAILS else 0)
