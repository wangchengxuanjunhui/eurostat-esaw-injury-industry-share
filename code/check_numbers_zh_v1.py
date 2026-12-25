# -*- coding: utf-8 -*-
"""Structure, numeric, table and citation assertions for Manuscript_zh_v1.md (round-012 Chinese submission draft).

Values are re-derived independently from 阶段2-Eurostat伤害类型行业/results_stage2.json and
阶段3-Eurostat伤害类型行业/results_v02_addendum.json.
"""
import json
import os
import re
import sys

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S2 = os.path.join(BASE, "阶段2-Eurostat伤害类型行业")
S3 = os.path.join(BASE, "阶段3-Eurostat伤害类型行业")
ZH = os.path.join(S3, "Manuscript_zh_v1.md")

with open(os.path.join(S2, "results_stage2.json"), encoding="utf-8") as fh:
    R = json.load(fh)
with open(os.path.join(S3, "results_v02_addendum.json"), encoding="utf-8") as fh:
    A = json.load(fh)
with open(ZH, encoding="utf-8") as fh:
    text = fh.read()

fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)


def norm(s):
    return s.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-").replace("\u00a0", " ")


ntext = norm(text)

CATS = ["INJ010", "INJ020", "INJ030", "INJ040", "INJ050", "INJ060",
        "INJ070", "INJ080", "INJ090", "INJ100", "INJ110", "INJ120"]
ZHNAME = {
    "INJ010": "伤口与浅表伤",
    "INJ020": "骨折",
    "INJ030": "脱位、扭伤与劳损",
    "INJ040": "创伤性截肢",
    "INJ050": "脑震荡与内部损伤",
    "INJ060": "烧伤、烫伤与冻伤",
    "INJ070": "中毒与感染",
    "INJ080": "溺水与窒息",
    "INJ090": "声音、振动与压力效应",
    "INJ100": "极端温度、光与辐射效应",
    "INJ110": "冲击、惊吓、暴力、攻击、威胁、在场",
    "INJ120": "多处损伤",
}
SECTORS = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L",
           "M", "N", "O", "P", "Q", "R", "S", "T", "U"]
SECTOR_ZH = {
    "A": "农林渔业", "B": "采矿与采石", "C": "制造业",
    "D": "电力、燃气、蒸汽与空调", "E": "供水、污水、废物管理与修复", "F": "建筑业",
    "G": "批发零售与机动车维修", "H": "运输与仓储", "I": "住宿与餐饮",
    "J": "信息与通信", "K": "金融与保险", "L": "房地产业",
    "M": "专业、科学与技术服务", "N": "行政与支持服务", "O": "公共管理与国防",
    "P": "教育", "Q": "卫生与社会工作", "R": "艺术、娱乐与休闲", "S": "其他服务",
    "T": "住户活动", "U": "国际组织活动",
}
FAT_INDS = ["A", "B", "C", "E", "F", "G", "H", "I", "M", "N", "O"]
ZH_ORDER_24 = ["INJ010", "INJ030", "INJ020", "INJ050", "INJ060", "INJ120",
               "INJ040", "INJ110", "INJ070", "INJ090", "INJ100", "INJ080"]


def f2(x):
    return f"{x * 100:.2f}"


def pc(x):
    return f"{x * 100:.2f}%"


def sp(x):
    v = x * 100
    if abs(v) < 0.005:
        return "0.00"
    return f"{v:+.2f}"


def pfmt(p):
    return "<0.0001" if p < 0.0001 else f"{p:.4f}"


def has(s):
    return s in ntext or norm(s) in ntext


def row(cells):
    return "| " + " | ".join(str(c) for c in cells) + " |"


# ------------------------------------------------------------------ 1. structure
lines = text.splitlines()
title_line = next(l for l in lines if l.startswith("# "))
title = title_line[2:].strip()
zh_chars = re.findall(r"[\u4e00-\u9fff]", title)
check(len(zh_chars) <= 25, f"title has {len(zh_chars)} Chinese characters (>25): {title}")
check("欧洲" in title and "伤害类型" in title and "严重度" in title, f"title keywords missing: {title}")

m = re.search(r"## 摘要\s*\n\n(.*?)\n\n\*\*关键词", text, re.S)
check(m is not None, "Chinese abstract block not found")
ca = m.group(1) if m else ""
for tag in ["【目的】", "【方法】", "【结果】", "【结论】"]:
    check(tag in ca, f"Chinese abstract missing {tag}")
check("主趋势样本12类伤害类型" in ca, "Chinese abstract trend sentence must say 12类")
check("13类" not in text, "stale 13类 typo present in manuscript")
m = re.search(r"\*\*关键词：\*\*\s*(.*)", text)
check(m is not None, "Chinese keywords missing")
kw_cn = [k.strip() for k in m.group(1).split("，") if k.strip()] if m else []
check(4 <= len(kw_cn) <= 6, f"Chinese keywords count {len(kw_cn)} not in 4-6: {kw_cn}")

m = re.search(r"## Abstract\s*\n\n(.*?)\n\n\*\*Keywords:\*\*", text, re.S)
check(m is not None, "English abstract block not found")
ea = m.group(1) if m else ""
for tag in ["**Purpose:**", "**Methods:**", "**Results:**", "**Conclusions:**"]:
    check(tag in ea, f"English abstract missing {tag}")
m = re.search(r"\*\*Keywords:\*\*\s*(.*)", text)
check(m is not None, "English keywords missing")
kw_en = [k.strip() for k in m.group(1).split(";") if k.strip()] if m else []
check(4 <= len(kw_en) <= 6, f"English keywords count {len(kw_en)} not in 1-6: {kw_en}")

for head in ["## 1 引言", "## 2 数据与方法", "## 3 结果", "## 4 讨论", "## 5 结论",
             "## 声明", "## 参考文献", "## 表", "## 图注", "## 补充材料"]:
    check(head in text, f"section heading missing: {head}")

# 5 main tables and 3 main figures + supplementary list
tab_titles = re.findall(r"^### 表(\d+) ", text, re.M)
check([int(x) for x in tab_titles] == [1, 2, 3, 4, 5], f"main table titles: {tab_titles}")
fig_caps = re.findall(r"^\*\*图(\d+)\*\*", text, re.M)
check([int(x) for x in fig_caps] == [1, 2, 3], f"main figure captions: {fig_caps}")
for s in ["补充表S1", "补充表S2", "补充表S3", "补充表S4", "补充表S5", "补充表S6", "补充表S7", "补充表S8", "补充图S1", "补充图S2"]:
    check(s in text, f"supplementary item missing in list: {s}")

# no placeholders
for bad in ["[To be confirmed]", "[To be completed]", "TBD", "TODO", "待补", "占位"]:
    check(bad not in text, f"placeholder residue: {bad}")

# ------------------------------------------------------------------ 2. Table 1
sf = R["sample_flow"]
for key, yr, sev in [("2014_D_GE4", "2014", "D_GE4"), ("2014_FAT", "2014", "FAT"),
                     ("2024_D_GE4", "2024", "D_GE4"), ("2024_FAT", "2024", "FAT")]:
    v = sf["by_year_sev"][key]
    f20 = str(v["fat_ge20"]) if sev == "FAT" else "—"
    f10 = str(v["fat_ge10"]) if sev == "FAT" else "—"
    r = row([yr, sev, v["has_total"], v["valid"], v["main"], v["thr10"], v["thr5"], f20, f10])
    check(has(r), f"Table 1A row missing: {r}")
    u = v["unk"]
    r = row([yr, sev, u["n"], pc(u["median"]), f"{pc(u['q1'])}-{pc(u['q3'])}",
             f"{pc(u['max'])} ({u['max_geo']})", u["n_gt10"], u["n_gt20"]])
    check(has(r), f"Table 1B row missing: {r}")
for s in ["1,364", "62行", "29起致死事故，全为未指明", "4起，全为其他", "23国", "17国", "27国", "19国"]:
    check(s in text, f"sample-flow fact missing: {s}")

# ------------------------------------------------------------------ 3. Table 2
for c in ZH_ORDER_24:
    d = R["composition_2024"]["D_GE4"][c]
    dt = A["composition_by_denominator"]["2024_D_GE4"]["total"][c]
    f = R["composition_2024"]["FAT"][c]
    ft = A["composition_by_denominator"]["2024_FAT"]["total"][c]
    r = row([c, ZHNAME[c], f"{f2(d['median'])}（{f2(d['q1'])}-{f2(d['q3'])}）", f2(dt["median"]),
             f"{f2(f['median'])}（{f2(f['q1'])}-{f2(f['q3'])}）", f2(ft["median"])])
    check(has(r), f"Table 2 row missing for {c}: {r}")

# ------------------------------------------------------------------ 4. Table 3
cats = R["paired_fat_minus_ge4"]["2024"]
cats14 = R["paired_fat_minus_ge4"]["2014"]
for c in ZH_ORDER_24:
    x = cats[c]
    x14 = cats14[c]
    r = row([c, ZHNAME[c],
             f"{sp(x['median'])}（{sp(x['q1'])}-{sp(x['q3'])}）",
             f"{sp(x['ci95'][0])}至{sp(x['ci95'][1])}",
             f"{x['n_pos']}/{x['n_neg']}/{x['n_zero']}",
             pfmt(x["wilcoxon"]["p_two_sided"]), pfmt(x["q_wilcoxon_bh"]),
             sp(x14["median"]), pfmt(x14["q_wilcoxon_bh"])])
    check(has(r), f"Table 3 row missing for {c}: {r}")

# ------------------------------------------------------------------ 5. Table 4
order4 = ["INJ010", "INJ020", "INJ030", "INJ040", "INJ050", "INJ060",
          "INJ070", "INJ080", "INJ090", "INJ100", "INJ110", "INJ120"]
def f2s(x):
    """Sign shown for the median column; CI bounds are shown without a leading plus."""
    v = x * 100
    if abs(v) < 0.005:
        return "0.00"
    return f"{v:.2f}"


for c in order4:
    d = A["trend_restricted_bflag"]["D_GE4_s12"][c]
    f = A["trend_restricted_bflag"]["FAT_s12"][c]
    r = row([c,
             sp(d["median"]), f"{f2s(d['ci95'][0])}至{f2s(d['ci95'][1])}",
             f"{d['n_up']}/{d['n_down']}/{d['n_zero']}", pfmt(d["q_wilcoxon_bh"]),
             sp(f["median"]), f"{f2s(f['ci95'][0])}至{f2s(f['ci95'][1])}",
             f"{f['n_up']}/{f['n_down']}/{f['n_zero']}", pfmt(f["q_wilcoxon_bh"])])
    check(has(r), f"Table 4 row missing for {c}: {r}")

# ------------------------------------------------------------------ 6. Table 5A
for s in SECTORS:
    v = R["industry_D_GE4"]["2024"][s]
    r = row([f"{s} {SECTOR_ZH[s]}", v["n"], v["top1"], f2(v["top1_median"]),
             v["top2"], f2(v["top2_median"]), f2(v["top_gap"]),
             "是" if v["tie_top_two"] else "否"])
    check(has(r), f"Table 5A row missing for sector {s}: {r}")

# ------------------------------------------------------------------ 7. Table 5B
for s in FAT_INDS:
    q = R["industry_paired_fat_minus_ge4_2024"][s]
    a = q["INJ010"]
    b = q["INJ120"]
    r = row([s, q["n_pairs"],
             sp(a["median"]), f"{sp(a['ci95'][0])}至{sp(a['ci95'][1])}",
             f"{a['n_pos']}/{a['n_neg']}", pfmt(a["q_industry_bh"]),
             sp(b["median"]), f"{sp(b['ci95'][0])}至{sp(b['ci95'][1])}",
             f"{b['n_pos']}/{b['n_neg']}", pfmt(b["q_industry_bh"])])
    check(has(r), f"Table 5B row missing for sector {s}: {r}")

# ------------------------------------------------------------------ 8. prose key values
key_values = [
    "41.81%", "39.93%", "25.40%", "24.55%", "18.16%", "17.47%",
    "45.13%", "41.25%", "24.68%", "22.59%", "+44.75", "+19.96", "-38.73",
    "34.29%", "45.48%", "26.59%", "55.30%", "20.34%", "29.12%",
    "24.89至52.71", "15.84至25.78", "-44.20至-26.62",
    "+38.34", "+24.70", "-38.05", "+38.76", "+18.36", "-38.51",
    "+2.65", "+0.13", "-0.29", "+6.48", "+1.17", "-3.35",
    "+2.06", "+5.97", "-3.18",
    "46.45%", "45.62%", "43.84%", "42.39%", "29.84%", "30.77%",
    "39.52%", "37.42%", "36.63%", "34.03%", "31.83%",
    "58.33%", "46.43%", "42.86%", "35.42%", "33.33%", "25.00%", "16.67%",
    "50.00%", "27.78%", "25.00%",
    "+57.45", "+45.64", "+42.59", "+34.14", "+33.17", "+22.19", "+18.71",
    "15.53", "51.46", "36.64", "38.03", "9.68", "28.10%至64.23%",
    "14.08%至44.10%", "1.02%至21.21%",
    "+39.15", "+19.04", "-38.32", "+43.06", "+20.72", "-38.12",
    "+46.65", "+18.96", "-32.92", "+39.76", "+24.61", "-39.76",
    "41.86%", "43.59%", "+37.68", "+20.36", "-33.12",
    "30.71%", "27.61%", "21.31%", "1.01%", "8.35%", "28.65%", "32.83%",
]
for s in key_values:
    check(has(s), f"key value missing in text: {s}")

# ------------------------------------------------------------------ 9. references and citation order
ref_sec = text.split("## 参考文献", 1)[1].split("## 表", 1)[0]
ref_lines = [l.strip() for l in ref_sec.splitlines() if l.strip().startswith("[")]
ref_nums = []
for l in ref_lines:
    m = re.match(r"\[(\d+)\]", l)
    if m:
        ref_nums.append(int(m.group(1)))
check(ref_nums == list(range(1, 24)), f"reference numbering not 1..23: {ref_nums}")
check(len(ref_lines) == 23, f"reference count {len(ref_lines)} != 23")
for s in ["张玉", "赵军", "周敏琪"]:
    check(s in ref_sec, f"self-citation author missing: {s}")
check(ref_sec.count("中国安全生产科学技术, 2025") == 3, "expected exactly 3 中国安全生产科学技术 self-citations")
for s in ["10.5271/sjweh.4132", "10.2785/40882", "10.2908/HSW_N2_07", "10.1016/j.ssci.2015.05.005",
          "10.1016/j.jsr.2008.10.009", "10.1016/j.shaw.2026.08.006", "10.1016/j.ssci.2014.02.009",
          "10.1016/j.psep.2019.11.027", "10.1016/S0140-6736(07)61602-X"]:
    check(s in ref_sec, f"DOI missing from references: {s}")

body = text.split("## 参考文献", 1)[0]
seen = []
for m in re.finditer(r"\[(\d+)(?:-(\d+))?\]", body):
    a = int(m.group(1))
    b = int(m.group(2)) if m.group(2) else a
    for n in range(a, b + 1):
        if n not in seen:
            seen.append(n)
check(seen == list(range(1, 24)), f"citation first-appearance order not 1..23: {seen}")
for n in range(1, 24):
    check(f"[{n}]" in ntext, f"reference {n} never cited in body")

# ------------------------------------------------------------------ 10. required elements
for s in ["目的", "方法", "结果", "结论", "中图分类号", "文献标志码", "利益冲突声明", "基金项目",
          "数据可用性", "作者贡献", "AI使用声明", "伦理声明", "STROBE", "eurostat-esaw-injury-industry-share"]:
    check(s in text, f"required element missing: {s}")
check("PSEP" not in text, "stale target-journal note residue (PSEP)")

# report
print(f"title Chinese chars: {len(zh_chars)} | title: {title}")
print(f"Chinese keywords: {len(kw_cn)} | English keywords: {len(kw_en)}")
print(f"references: {len(ref_lines)} | citations first appearance: {seen}")
print(f"checks run, failures: {len(fails)}")
if fails:
    for f in fails[:80]:
        print("FAIL:", f)
    sys.exit(1)
print("RESULT: PASS")
