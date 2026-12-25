# -*- coding: utf-8 -*-
"""Independent verification for STROBE_checklist_zh_v1.md against Manuscript_zh_v1.md."""
import hashlib
import io
import json
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
MS = os.path.join(BASE, "Manuscript_zh_v1.md")
ST = os.path.join(BASE, "STROBE_checklist_zh_v1.md")
OUT = os.path.join(BASE, "verify_strobe_zh_v1.json")

fails = []
checks = 0


def check(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)


raw = io.open(MS, "rb").read()
ms_text = raw.decode("utf-8").replace("\r\n", "\n")
ms = ms_text.splitlines()
no_ws = re.sub(r"\s", "", ms_text)

# ---- manuscript size facts ----
check(len(ms) == 326, f"manuscript line count {len(ms)} != 326")
check(len(ms_text) == 31817, f"manuscript char count {len(ms_text)} != 31817")
check(len(no_ws) == 28584, f"manuscript non-whitespace count {len(no_ws)} != 28584")
check(len(raw) == 51495, f"manuscript byte count {len(raw)} != 51495")
check(hashlib.sha256(raw).hexdigest() ==
      "f076999413087b0eafdca07e77a050d4cbca1d5ec8131db30a9540bd3011add3",
      "manuscript sha256 mismatch")
check("13类" not in ms_text and "13 类" not in ms_text, "stale 13类 present in manuscript")

anchors = {
    1: "中文投稿稿 v1",
    3: "# 欧洲21个行业职业事故伤害类型构成及严重度差异分析",
    5: "**作者：** 王呈瑄",
    7: "**单位：** 中国矿业大学 安全工程学院",
    9: "0009-0002-9609-2968",
    11: "中图分类号",
    13: "## 摘要",
    15: "【目的】",
    17: "**关键词：**",
    19: "## Abstract",
    21: "**Purpose:**",
    23: "**Keywords:**",
    25: "## 1 引言",
    37: "## 2 数据与方法",
    39: "### 2.1 数据来源与指标",
    45: "### 2.2 样本构建与定义",
    49: "### 2.3 结局与统计分析",
    55: "### 2.4 研究规模、偏倚与缺失",
    59: "## 3 结果",
    61: "### 3.1 样本覆盖、报告完整度与旗标",
    65: "### 3.2 国家层面伤害类型构成",
    69: "### 3.3 同国同年FAT减D_GE4配对差",
    73: "### 3.4 2014至2024年变化",
    77: "### 3.5 行业层非致死构成与首位类型",
    81: "### 3.6 行业层致死构成与配对差",
    87: "### 3.7 国家间离散度与敏感性分析",
    91: "## 4 讨论",
    101: "## 5 结论",
    105: "## 声明",
    121: "## 参考文献",
    169: "## 表",
    301: "## 图注",
    315: "## 补充材料",
}
for n, key in anchors.items():
    check(key in ms[n - 1], f"anchor missing at L{n}: {key}")

tables = {171: "### 表1", 194: "### 表2", 214: "### 表3", 234: "### 表4", 254: "### 表5"}
for n, key in tables.items():
    check(ms[n - 1].startswith(key), f"table heading missing at L{n}: {key}")
notes = {192: "注：", 212: "注：", 232: "注：", 252: "注：", 299: "注："}
for n, key in notes.items():
    check(ms[n - 1].startswith(key), f"table note missing at L{n}: {key}")
for n, key in {303: "**图1**", 305: "**Figure 1**", 307: "**图2**",
               309: "**Figure 2**", 311: "**图3**", 313: "**Figure 3**"}.items():
    check(ms[n - 1].startswith(key), f"figure legend missing at L{n}: {key}")

# ---- abstracts, keywords, references, supplementary list ----
zh_abs = ms[14]
check(len(zh_abs) == 840, f"Chinese abstract chars {len(zh_abs)} != 840")
for tag in ["【目的】", "【方法】", "【结果】", "【结论】"]:
    check(tag in zh_abs, f"Chinese abstract missing {tag}")
check("主趋势样本12类伤害类型" in zh_abs, "Chinese abstract trend sentence must say 12类")
for s in ["41.81%", "39.93%", "45.13%", "41.25%", "24.68%", "22.59%",
          "+44.75", "+19.96", "−38.73", "20对", "25对", "11个", "7个"]:
    check(s in zh_abs, f"Chinese abstract missing value {s}")

m = re.search(r"## Abstract\s*\n\n(.*?)\n\n\*\*Keywords", ms_text, re.S)
check(m is not None, "English abstract block not found")
if m:
    ea = re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", "", m.group(1))
    en_words = len(ea.split())
    check(en_words == 364, f"English abstract words {en_words} != 364")
    for tag in ["**Purpose:**", "**Methods:**", "**Results:**", "**Conclusions:**"]:
        check(tag in m.group(1), f"English abstract missing {tag}")
kw_zh = [x.strip() for x in ms[16].replace("**关键词：**", "").strip().split("，") if x.strip()]
kw_en = [x.strip() for x in ms[22].replace("**Keywords:**", "").strip().split(";") if x.strip()]
check(len(kw_zh) == 5, f"Chinese keywords {len(kw_zh)} != 5")
check(len(kw_en) == 5, f"English keywords {len(kw_en)} != 5")

refs = [ln for ln in ms[122:167] if ln.strip()]
check(len(refs) == 23, f"reference lines {len(refs)} != 23")
ref_nums = [int(re.match(r"^\[(\d+)\] ", r).group(1)) for r in refs if re.match(r"^\[(\d+)\] ", r)]
check(ref_nums == list(range(1, 24)), f"reference numbering mismatch: {ref_nums}")
ref_text = "\n".join(refs)
check(ref_text.count("中国安全生产科学技术, 2025") == 3, "expected 3 Chinese journal self-citations")
check("VON ELM" in refs[-1], "STROBE reference not last")
check("10.2908/HSW_N2_07" in ref_text, "hsw_n2_07 DOI missing")
for nm in ["张玉", "赵军", "周敏琪"]:
    check(nm in ref_text, f"self-citation missing: {nm}")

supp = "\n".join(ms[314:326])
for s in ["补充表S1", "补充表S2", "补充表S3", "补充表S4", "补充表S5", "补充表S6",
          "补充表S7", "补充表S8", "补充图S1", "补充图S2"]:
    check(s in supp, f"supplementary list missing {s}")

# ---- checklist structure ----
st_text = io.open(ST, encoding="utf-8").read()
st_lines = st_text.splitlines()
check(st_lines[0].startswith("# STROBE 清单 · 中文投稿稿 v1"), "checklist title line mismatch")
check("Manuscript_zh_v1.md" in st_text, "manuscript name missing")

rows = [ln for ln in st_lines if re.match(r"^\| \d+[a-e]? \|", ln)]
check(len(rows) == 34, f"STROBE rows {len(rows)} != 34")
ids = [re.match(r"^\| (\d+[a-e]?) \|", r).group(1) for r in rows]
expected_ids = ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10",
                "11", "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c",
                "14a", "14b", "14c", "15", "16a", "16b", "16c", "17", "18",
                "19", "20", "21", "22"]
check(ids == expected_ids, "STROBE item ids mismatch")
statuses = [r.split("|")[4].strip() for r in rows]
check(statuses.count("Reported") == 33, f"Reported count {statuses.count('Reported')} != 33")
check(statuses.count("N/A") == 1, f"N/A count {statuses.count('N/A')} != 1")
check(statuses.count("Partial") == 0 and statuses.count("Pending") == 0,
      "unexpected Partial/Pending rows")
check(statuses[ids.index("6b")] == "N/A", "item 6b not N/A")
check(statuses[ids.index("22")] == "Reported", "item 22 not Reported")
check("| Reported | 33 |" in st_text and "| N/A | 1 |" in st_text
      and "| Partial | 0 |" in st_text and "| Pending | 0 |" in st_text,
      "summary table mismatch")
check("## 汇总" in st_text, "summary heading missing")
check("## 与英文工作稿 v0.3 清单的口径差异" in st_text, "version-diff section missing")
check("## 后续步骤" in st_text, "next-steps section missing")
for token in ["326 行", "31,817 字符", "28,584", "840 字", "364 词", "23 条",
              "表1 至表5", "图1 至图3", "补充表 S1 至 S8", "补充图 S1 至 S2",
              "verify_strobe_zh_v1.py", "check_numbers_zh_v1.py",
              "verify_supplementary_zh_v1.py"]:
    check(token in st_text, f"size/structure token missing in checklist: {token}")
check("13类" not in st_text and "13 类" not in st_text, "stale 13类 in checklist")
check("Pending | 1" not in st_text, "stale Pending 1 summary")

row_map = {}
for r in rows:
    rid = re.match(r"^\| (\d+[a-e]?) \|", r).group(1)
    row_map[rid] = r
    parts = r.split("|")
    item = parts[2].strip()
    loc = parts[3].strip()
    note = parts[5].strip()
    check(bool(item), f"row {rid} item empty")
    check(bool(note) and len(note) > 30, f"row {rid} note too short")
    nums = [int(x) for x in re.findall(r"L(\d+)", loc)]
    check(bool(nums), f"row {rid} has no line anchor")
    for x in nums:
        check(1 <= x <= 326, f"row {rid} line anchor L{x} out of range")

anchored = [
    ("1a", 3, "职业事故伤害类型构成及严重度差异分析"),
    ("1a", 35, "描述性生态学研究"),
    ("1a", 41, "hsw_n2_07"),
    ("1b", 15, "【目的】"),
    ("1b", 15, "39.93%"),
    ("1b", 15, "主趋势样本12类伤害类型"),
    ("2", 27, "290万例死亡"),
    ("2", 29, "hsw_n2_07"),
    ("2", 33, "尚未给出"),
    ("3", 35, "同国同年"),
    ("4", 41, "hsw_n2_07"),
    ("4", 47, "TOTAL"),
    ("5", 41, "JSON-stat 2.0"),
    ("5", 41, "2026-09-25"),
    ("6a", 47, "0.20"),
    ("6b", 71, "配对差"),
    ("6b", 75, "表4"),
    ("7", 43, "Share_c"),
    ("7", 51, "P1"),
    ("8", 29, "ESAW"),
    ("8", 43, "残差份额"),
    ("9", 57, "缺失值未插补"),
    ("9", 99, "存在局限"),
    ("10", 57, "功效计算"),
    ("10", 63, "62行"),
    ("11", 53, "2,000次"),
    ("11", 57, "缺失值未插补"),
    ("12a", 51, "判定规则"),
    ("12a", 53, "Python 3.14.7"),
    ("12b", 79, "未进行行业间正式比较"),
    ("12b", 89, "EU27_2020"),
    ("12c", 63, "IE"),
    ("12c", 63, "29起"),
    ("12d", 53, "国家均值"),
    ("12d", 89, "EU27_2020"),
    ("12e", 89, "+39.15"),
    ("12e", 89, "43.59%"),
    ("13a", 63, "28国"),
    ("13a", 63, "25国"),
    ("13b", 63, "英国无2024年行"),
    ("13b", 192, "断序列旗标"),
    ("13c", 326, "补充图S2"),
    ("13c", 63, "表1汇总样本流"),
    ("14a", 67, "41.81%"),
    ("14a", 67, "100.00%"),
    ("14a", 79, "16个行业"),
    ("14b", 63, "74.10%"),
    ("14b", 83, "8/18"),
    ("14c", 47, "23国"),
    ("14c", 79, "n=13至28"),
    ("15", 71, "0.0006"),
    ("15", 83, "8/18"),
    ("16a", 71, "+44.75"),
    ("16a", 75, "+2.65"),
    ("16b", 192, "2014年BE"),
    ("16b", 232, "Wilcoxon"),
    ("16b", 252, "趋势样本"),
    ("16b", 299, "行业配对差"),
    ("16c", 43, "不是发生率"),
    ("16c", 93, "不估计每名工人的风险"),
    ("17", 89, "剔除DE"),
    ("17", 75, "补充表S4"),
    ("18", 93, "41.81%"),
    ("18", 93, "7个行业"),
    ("19", 99, "存在局限"),
    ("19", 99, "ESAW变量编码"),
    ("20", 93, "官方统计产品"),
    ("20", 95, "30.71%"),
    ("20", 97, "中国"),
    ("21", 99, "生态学分析"),
    ("21", 103, "31个欧洲国家"),
    ("22", 107, "利益冲突声明"),
    ("22", 111, "eurostat-esaw-injury-industry-share"),
    ("22", 119, "STROBE"),
]
for rid, n, key in anchored:
    check(key in ms[n - 1], f"cited anchor L{n} content changed: {key}")
    check(key in row_map[rid], f"row {rid} missing anchor token {key}")

for bad in ["；", "“", "”", "——", "……"]:
    check(bad not in st_text, f"forbidden punctuation present: {bad!r}")

result = {
    "checks": checks,
    "failures": len(fails),
    "verdict": "PASS" if not fails else "FAIL",
    "manuscript_lines": len(ms),
    "manuscript_chars": len(ms_text),
    "manuscript_nows": len(no_ws),
    "manuscript_bytes": len(raw),
    "manuscript_sha256": hashlib.sha256(raw).hexdigest(),
    "strobe_rows": len(rows),
    "reported": statuses.count("Reported"),
    "na": statuses.count("N/A"),
    "checklist_chars": len(st_text),
    "checklist_bytes": len(st_text.encode("utf-8")),
    "fails": fails[:50],
}
with open(OUT, "w", encoding="utf-8") as fh:
    json.dump(result, fh, ensure_ascii=False, indent=1)
print(f"checks={checks} failures={len(fails)}")
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
