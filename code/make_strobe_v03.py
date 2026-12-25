# -*- coding: utf-8 -*-
"""Generate STROBE_checklist_v0.3.md for round-012 candidate 1 (hsw_n2_07).

Anchors and counts are asserted against Manuscript_draft_v0.3.md before writing.
"""
import io
import os
import re

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat伤害类型行业"
MS = os.path.join(BASE, "Manuscript_draft_v0.3.md")
OUT = os.path.join(BASE, "STROBE_checklist_v0.3.md")

ms_text = io.open(MS, encoding="utf-8").read()
ms = ms_text.split("\n")

fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)


# --- manuscript facts ---
check(len(ms) == 646 and ms[-1] == "", f"line split {len(ms)}")
ms_lines = ms_text.splitlines()
check(len(ms_lines) == 645, f"manuscript lines {len(ms_lines)} != 645")
check(len(ms_text) == 98111, f"manuscript chars {len(ms_text)} != 98111")
check(len(ms_text.encode("utf-8")) == 98616, f"bytes {len(ms_text.encode('utf-8'))} != 98616")

m = re.search(r"## Abstract\s*\n\n(.*?)\n\n\*\*Keywords", ms_text, re.S)
check(m is not None, "abstract block not found")
abstract = m.group(1) if m else ""
check(len(abstract.split()) == 196, f"abstract words {len(abstract.split())} != 196")
kw = re.search(r"\*\*Keywords:\*\*\s*(.*)", ms_text).group(1)
kws = [k.strip() for k in kw.split(";") if k.strip()]
check(len(kws) == 6, f"keywords {len(kws)} != 6")

for n, key in {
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
}.items():
    check(key in ms_lines[n - 1], f"anchor missing at L{n}: {key}")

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
    check(ms_lines[n - 1].startswith(key), f"table heading missing at L{n}: {key}")

notes = {253: "Note.", 325: "Note.", 344: "Note.", 382: "Note.", 401: "Note.",
         439: "Note.", 458: "Note.", 514: "Note.", 550: "Note.", 605: "Note.", 627: "Note."}
for n, key in notes.items():
    check(ms_lines[n - 1].startswith(key), f"table note missing at L{n}: {key}")

for n, k in {633: "**Figure 1.**", 635: "**Figure 2.**", 637: "**Figure 3.**",
             639: "**Figure 4.**", 641: "**Figure 5.**"}.items():
    check(ms_lines[n - 1].startswith(k), f"figure legend missing at L{n}: {k}")

refs = [ln for ln in ms_lines[198:218] if ln.startswith("- ")]
check(len(refs) == 20, f"reference count {len(refs)} != 20")
check(any("von Elm" in r for r in refs), "von Elm STROBE reference missing")
check(any("Takala" in r for r in refs) and any("Eurostat" in r for r in refs), "core refs missing")

placeholder_lines = [7, 9, 175, 179, 181, 183, 185, 187, 189, 191]
for n in placeholder_lines:
    s = ms_lines[n - 1]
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
    73: ["no a priori sample size or power calculation", "28 countries for D_GE4 and 20 countries for FAT",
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
    151: ["central finding", "reported-total denominator", "did not include the ESAW event variables"],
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
        check(k in ms_lines[n - 1], f"fact missing at L{n}: {k}")

if fails:
    for f in fails:
        print("FAIL:", f)
    raise SystemExit(1)

ROWS = [
    ("1a", "标题或摘要中用通用术语指明研究设计", "Title L3, Abstract L15", "Reported",
     "Title 写明 a descriptive ecological analysis，Abstract 首句说明数据来源 hsw_n2_07（21 个一位 NACE 部门，31 国，2014 与 2024），§1 L31 明示 The analysis is descriptive and ecological."),
    ("1b", "摘要给出信息均衡的概述", "Abstract L15", "Reported",
     "非结构摘要 196 词（check_numbers_v03.py 断言 150 至 200 且等于 196），含数据来源与口径（hsw_n2_07，12 类已指明伤害合计 s12 与报告合计 TOTAL 双主分母，无信息份额不高于 20% 主样本），2024 年 D_GE4 28 国与 FAT 20 国，D_GE4 伤口浅表伤中位 41.81%（s12）与 39.93%（TOTAL），FAT 多处损伤 45.13% 与 41.25%，同国年 FAT 减 D_GE4 差 +44.75、+19.96、−38.73 百分点（20 对，p < 0.001，TOTAL 分母 +38.76、+18.36、−38.51），行业层伤口差 11/11 为负与多处损伤差 7 个 nominal q < 0.05 并注明描述性，2014 同向，2014 至 2024 多重校正后无显著变化，行业与致死小计数限制与结论句。CI 与检验明细见正文与 Table 3"),
    ("2", "科学背景与立论依据", "1. Introduction L23–31", "Reported",
     "全球职业伤害负担（Takala et al., 2023，L23），ESAW 框架与 hsw_n2_07 自 2014 年起覆盖 31 国、伤害类型变量含 12 类已指明加 OTH 与 UNK（L25），官方 Statistics Explained 仅报 EU 合计与 10 个选定行业 2023 年非致死分布并提示高无信息份额使份额成为下界（L27），国家与欧洲报告与编码差异研究（Molinero-Ruiz et al., 2015，Merisalu et al., 2019，Kreshpaj et al., 2021，Jacinto and Guedes Soares, 2008，L27），跨国事故率决定因素与严重度比较文献（L29），空白句写明尚未有国家层与同国配对的行业×伤害类型构成描述（L29）"),
    ("3", "明确研究目标（含假设）", "1. Introduction L31", "Reported",
     "四个问题：(i) 2024 与 2014 年 12 类已指明伤害类型在国家与 21 个 NACE 部门分布，(ii) 同国年 FAT 与 D_GE4 伤害类型谱是否不同，(iii) 2014 至 2024 同国构成是否变化，(iv) 对分母、无信息阈值、小致死计数、2014 断序列旗标、国家集合、行业筛选与 EU27 汇总的敏感性。L31 同时说明数据核查发现全未指明或全 OTH 国年，故主分析用 12 类分母并单列排除国年。明示描述性与生态学，不设方向性假设"),
    ("4", "在正文早期给出研究设计要素", "Title L3, Abstract L15, §2.1 L39–47, §2.2 L51–55", "Reported",
     "基于 Eurostat ESAW hsw_n2_07 已发布汇总统计的跨国生态学分析，31 国，2014 与 2024 两个比较年，观察单位为国家、国家-年与国家-年-部门，严重度 D_GE4 与 FAT，双主分母 s12 与 TOTAL"),
    ("5", "研究现场、地点、相关日期", "§2.1 L39–41", "Reported",
     "Eurostat dissemination API（JSON-stat 2.0）2026-12-25 检索，hsw_n2_07 更新日 2026-09-25，DOI 10.2908/HSW_N2_07，31 个两字母国家码逐一列出（AT 至 UK）与聚合码 EU27_2020，unit=NR，年份 2014 与 2024，21 个一位 NACE 部门 A 至 U 加 unknown，伤害维度 12 类已指明加 OTH、UNK、TOTAL，严重度 D_GE4 与 FAT（L39–41）"),
    ("6a", "纳入/排除标准、来源与选择方法", "§2.2 L51–55, §3.1 L81–83, Table 1 L224–253", "Reported",
     "有效国年 = TOTAL > 0 且 12 类合计 > 0（L51）。主样本 = 有效且 UNK/TOTAL 不超过 0.20（按四位小数比较，L51）。阈值样本 0.10 与 0.05，FAT 计数敏感性至少 20 起与至少 10 起（L51）。行业层行有效 = 部门 TOTAL > 0 且部门 12 类合计 > 0 且部门无信息份额不超过 0.20（L53）。部门 FAT 主表只报 2024 年至少 10 个主样本国家的 11 个部门（A、B、C、E、F、G、H、I、M、N、O）（L53）。主比较年 2014 与 2024，主趋势样本剔除 2014 带 b 旗标五国（BE、EL、FR、NL、NO）且两年均入主样本（D_GE4 23 国、FAT 17 国），无限定共同面板 27 与 19 国为敏感性（L55）。2024 FAT 主样本 20 国与 2014 年 28 与 25 国见 L81 与 Table 1 L228–242"),
    ("6b", "配对研究给出配对标准", "§2.2 L55, §2.3 L59–63", "N/A",
     "非匹配的病例对照或队列设计。同国年 FAT 与 D_GE4 配对与 2014 与 2024 同国配对均为同一国家或同一国年的自身比较，配对条件为同国年两种严重度均入主样本（2024 年 20 对、2014 年 25 对）与两年均入主样本（主趋势样本 D_GE4 23 国、FAT 17 国，无限定共同面板 27 与 19 国）"),
    ("7", "明确定义结局、暴露、预测因子、混杂因素、效应修饰因子", "§2.1 L43–47, §2.2 L51–55, §2.3 L59–63", "Reported",
     "结局 = 12 个已指明伤害类型（INJ010 至 INJ120，逐项列于 L41）的份额，主分母为 12 类合计（公式 L45），并报 s13（12 类加 OTH）与官方报告合计 TOTAL（L47）作为对照，s12 与 TOTAL 为双主分母（Table 2B、Table 3B）。次级指标为无信息份额（UNK/TOTAL）、覆盖比（12 类合计/TOTAL）与残差份额（1 减覆盖比减无信息份额，L47）。部门层结局同口径并按部门行过滤（L53）。五项主要结局 P1 至 P5 与次要结局 S1 至 S6 见 L59–61。无暴露变量与混杂调整，部门、严重度、阈值与国家集仅作描述性分层"),
    ("8", "给出诊断标准（如有）或数据测量方法", "§1 L25, §2.1 L39–47, §2.2 L51–55", "Reported",
     "hsw_n2_07 的 NACE Rev.2 活动维度与伤害维度 12 个已指明类别加 OTH、UNK、TOTAL（L41），严重度 D_GE4（超过 3 个日历日缺勤的非致死事故）与 FAT（致死事故）（L41），ESAW 汇总方法学（European Commission, Eurostat, 2013，L39），伤害类型与身体部位及事件变量的区别（L25）。份额公式 L45 与对照分母 L47，无信息份额、覆盖比与残差份额定义 L47。跨国家测量可比性由无信息份额、覆盖比与 b 旗标等完整度指标与阈值处理（L51–55、L83），无外部诊断检验"),
    ("9", "说明为控制潜在偏倚所做的努力", "§2.1 L47, §2.2 L51–55, §2.4 L69, §2.5 L73, §4 L157, Limitations L163", "Reported",
     "列举国家报告制度在伤害类型记录与分类上的差异、无信息份额（FAT 明显高于 D_GE4）、b 断点旗标、国家与部门层小致死计数、国家集合随时间变化与行业结构、就业与报告实践的生态混杂（L73）。应对含无信息份额不高于 20% 主样本门槛与 10% 与 5% 阈值敏感性、FAT 至少 20 起与至少 10 起子集、剔除 2014 b 旗标五国、固定面板、留一国家、行业筛选口径对照、两年合并谱、计数加权、EU27 基准、无阈值首位规则与剔除 DE、IS、IT（L69、L133–143、Table 8 L607–627），并明示未插补与未公开注册（L73、L163）"),
    ("10", "说明样本量如何确定", "§2.5 L73, §3.1 L81", "Reported",
     "无先验样本量或功效计算，纳入全部符合规则的国家-年、国家-年-部门与国家（L73）。国家-年-部门矩阵 1,364 行（31 国 × 2 年 × 22 个 NACE 代码），TOTAL 行 62（2014 年 31 国、2024 年 30 国，英国无 2024 行共缺 22 个部门行）。2024 D_GE4 有效 30 国主样本 28 国、2024 FAT 有效 28 国主样本 20 国，2014 D_GE4 与 FAT 各 31 国有效、主样本 28 与 25 国（L81、Table 1 L224–253）。行业层 2024 D_GE4 n = 13 至 28，FAT 达标 11 个部门 n = 10 至 20（L109、L117）"),
    ("11", "说明定量变量如何处理", "§2.3 L61–63, §2.4 L67", "Reported",
     "份额由计数按 L45 公式计算，中位与四分位用同一 index-based 方法（L67）。bootstrap 95% 百分位区间按国家有放回重抽样 2,000 次（seed 20261225），同一比较内各伤害类型共用同一组重抽样（L67）。配对检验用 Wilcoxon 符号秩（含并列校正正态近似）、配对符号翻转置换 20,000 次与符号检验，均双侧（L67）。合并配对以国家均值为检验单位，2024 FAT 国家层份额算 Wilson 95% 二项区间并按中位汇总（L67）。BH q 在 12 类族内与 11 部门族内计算（L63）。缺失不插补（L73）"),
    ("12a", "统计方法（含混杂控制）", "§2.3 L63, §2.4 L67–69", "Reported",
     "描述性汇总（中位、四分位、国家数）、同国年 FAT 减 D_GE4 差、同国配对变化、国家整群 bootstrap、Wilcoxon 符号秩、符号翻转置换、符号检验、BH q、Wilson 区间、计数加权与部门层描述。判定规则为方向一致且 bootstrap 95% 区间不含零时报为构成差异，否则仅描述（L63）。明示描述性生态学，无回归模型与混杂控制，无因果解释（L31、L47、L149）。软件版本 Python 3.14.7、NumPy 2.5.3、pandas 3.1.1、SciPy 1.18.1（L69）"),
    ("12b", "亚组与交互分析方法", "§2.2 L53, §2.3 L61–63, §2.4 L69, §3.5–3.6 L109–123, §3.8 L133–143, Table 5 L460–514, Table 6 L516–550, Table 8 L607–627", "Reported",
     "按严重度（D_GE4 与 FAT）、年份（2014 与 2024）、部门（21 个 NACE 一位大类，FAT 主表限 2024 年至少 10 个主样本国家的 11 个部门）、无信息阈值（10% 与 5%）、FAT 计数阈值（至少 20 起与至少 10 起）、b 旗标（剔除 2014 五国）、国家集合（固定面板、留一、剔除 DE、IS、IT）、行业筛选口径、两年合并谱、计数加权、EU27 基准与无阈值首位规则分层。首位类型规则见 L61（前两位中位差至少 5 个百分点才称单一首位）。P1 至 P5 在带日期分析计划中预指定（L59），次要结局 S1 至 S6 见 L61，其余为敏感性。部门层未作正式组间检验或排名（L109、L111、L117），部门致死小计数 q 值不作确证证据（L63）"),
    ("12c", "缺失数据处理", "§2.2 L51, §2.5 L73, §3.1 L81–83, Table 1 Panel C L244–251, §4 L157", "Reported",
     "不插补（L73）。有效国年 12 类计数完整。有效国年无信息份额中位：2014 D_GE4 1.21%（Q1 0.20% 至 Q3 3.14%，最大 95.20% CH，大于 10% 4 个、大于 20% 3 个），2014 FAT 4.56%（0.00%–17.80%，最大 57.05% FR，13 与 6），2024 D_GE4 1.13%（0.12%–3.06%，最大 95.21% CH，4 与 2），2024 FAT 4.03%（0.00%–25.00%，最大 74.10% FR，9 与 8）（L83、Table 1 Panel C L246–251）。2024 FAT 有效 28 国中 IE（29 起全 UNK）与 LU（4 起全 OTH）因 12 类合计为零无效，BE、CH、CZ、DK、FR、HR、IT、NO 超 20% 阈值（L81）。英国无 2024 行（L81）。以至少 20 起与至少 10 起致死事故为阈值时，2024 年 FAT 主样本分别为 15 国与 17 国（L81）。全部国别计数与份额将在补充表落盘（L53、L179）"),
    ("12d", "抽样策略与权重", "§2.4 L67, §3.8 L143, Table 8 S10–S11 L622–627", "Reported",
     "使用已发布汇总计数，无个体抽样权重，每个国家-年或国家-年-部门贡献一个份额，跨国中位按国年等权（L67）。区间用国家整群 bootstrap（2,000 次，seed 20261225）。合并配对以国家均值为检验单位（L67）。EU27_2020 为报告国人口加权汇总，不是国家层观测，也不是国家层设计的分析单元，仅作同分母外部基准（L143、Table 8 注 L627）。计数加权配对均值为敏感性（2024 INJ120 +37.68 点，CI 18.69–54.39，L141）"),
    ("12e", "敏感性分析", "§2.4 L69, §3.8 L133–143, Table 8 L607–627", "Reported",
     "s13 与 TOTAL 分母（2024 INJ120 与 INJ050 与 INJ010 +39.15、+19.04、−38.32 与 +38.76、+18.36、−38.51，2014 +29.30、+22.90、−32.99 与 +24.27、+21.39、−32.60），无信息阈值 10% 与 5%（2024 配对 +43.06、+20.72、−38.12 与 +46.65、+18.96、−32.92，2014 +23.73、+28.69、−30.05 与 +21.38、+28.28、−29.90），FAT 计数阈值至少 20 起与至少 10 起（2024 +46.44、+19.19、−33.28 与 +46.44、+20.72、−38.12，2014 +38.34、+28.28、−34.86 与 +39.74、+26.49、−36.45），剔除 2014 b 旗标五国（2014 配对 +39.76、+24.61、−39.76），固定面板 27 与 19 国，留一国家范围，剔除 DE、IS、IT（+46.61、+19.96、−39.46），行业筛选口径对照，两年合并谱，计数加权均值，EU27 基准与无阈值首位规则（L133–143、Table 8 L607–627）"),
    ("13a", "各阶段参加（国家-年与国家）数", "§2.5 L73, §3.1 L81, Table 1 L224–253, Figure 1 L633", "Reported",
     "国家-年-部门矩阵 1,364 行，TOTAL 行 62（2014 31 国、2024 30 国）。2024 D_GE4 有数据 30 国全部有效，主样本 28 国（CH、NO 排除），阈值 10% 与 5% 为 26 与 25 国。2024 FAT 有效 28 国，主样本 20 国（IE、LU 无效，BE、CH、CZ、DK、FR、HR、IT、NO 超阈值），阈值 10% 与 5% 为 19 与 14 国，至少 20 起与至少 10 起为 15 与 17 国。2014 两类各 31 国有效，D_GE4 主样本 28 国（CH、NO、SE 排除），FAT 主样本 25 国（CH、DK、FR、LU、NO、SE 排除），阈值 10% 与 5% 为 18 与 16 国，至少 20 起与至少 10 起为 21 与 22 国。2024 主配对 20 对、2014 年 25 对，主趋势样本 D_GE4 23 国与 FAT 17 国，无限定共同面板 27 与 19 国（Table 1 L228–251）。各 n 口径由 check_numbers_v03.py 断言"),
    ("13b", "未参加原因", "§3.1 L81–83, Table 1 Panel B L235–242, Figure 1 L633", "Reported",
     "英国无 2024 行（22 个部门行缺失，L81）。2024 FAT 有效 28 国中 IE（29 起全 UNK）与 LU（4 起全 OTH）因 12 类合计为零无效，BE、CH、CZ、DK、FR、HR、IT、NO 超 20% 阈值。2024 D_GE4 CH、NO 超阈值，2014 D_GE4 CH、NO、SE 超阈值，2014 FAT CH、DK、FR、LU、NO、SE 超阈值（L81、Table 1 Panel B L239–242）。2014 五国 BE、EL、FR、NL、NO 全部部门与伤害类型单元格带 b 旗标，2024 无旗标（L83）。2024 FAT 无信息份额大于 10% 的九国 BE、CH、CZ、DK、FR、HR、IT、LV、NO 与 D_GE4 四国 CH、DK、IE、NO（L83）"),
    ("13c", "流程图", "Figure legends L633, `figures/Figure1_sample_flow.png/.tif`, `figures/Figure1_source.csv`", "Reported",
     "Figure 1 Panel A 为 2014 与 2024 年各严重度有效与主样本国家数，Panel B 为有效国年无信息份额中位与最大值及 20% 阈值线，图注与源数据 Figure1_source.csv 由 figures/verify_figures.json 断言"),
    ("14a", "参与者特征（含暴露与结局分布）", "§3.1 L83, §3.2 L87–91, §3.3 L95–97, §3.6 L117–119, §3.7 L127–129, Table 1 L224–253, Table 2 L255–325, Table 6 L516–550, Table 7 L552–605", "Reported",
     "报告完整度见 L83。2024 年主样本 D_GE4（28 国）INJ010 41.81%（Q1 31.20 至 Q3 46.73，CI 34.29–45.48，最低 NL 11.23%，最高 MT 62.68%）、INJ030 25.40%、INJ020 18.16%、INJ050 2.87%、INJ060 2.13%、INJ120 1.49%（L87）。2024 FAT（20 国）INJ120 45.13%（19.12–57.14，CI 26.59–55.30，最低 DE 0.00%，最高 CY 100.00%）、INJ050 24.68%（20.00–29.68，CI 20.34–29.12）、INJ020 6.45%、INJ080 4.90%、INJ010 3.34%（L89）。2014 D_GE4（28 国）前三 INJ010 41.26%、INJ030 25.44%、INJ020 17.58%，FAT（25 国）INJ120 38.46%、INJ050 30.08%（L91）。TOTAL 分母 2024 D_GE4 前三 39.93%、24.55%、17.47%，FAT 前三 41.25%、22.59%、5.49%（L87–89、Table 2B L327–344）。行业层 2024 D_GE4 21 个部门中 INJ010 首位 16 个、INJ030 首位 5 个、并列 6 个（L109），2024 FAT 11 个达标部门中位计数 1.0 至 13.5 起与部门份额（L117–119），国家间离散度与 Wilson 区间中位（L127–129、Table 7 L552–605）"),
    ("14b", "各变量缺失数", "§2.5 L73, §3.1 L81–83, Table 1 Panel C L244–251", "Reported",
     "有效国年 12 类计数无缺失。有效国年无信息份额中位与最大及大于 10% 与大于 20% 计数见 L83 与 Table 1 Panel C L248–251（2014 D_GE4 1.21% 最大 95.20% CH，2014 FAT 4.56% 最大 57.05% FR，2024 D_GE4 1.13% 最大 95.21% CH，2024 FAT 4.03% 最大 74.10% FR）。2024 FAT 有效 28 国中 IE 29 起全 UNK 与 LU 4 起全 OTH 无效，BE、CH、CZ、DK、FR、HR、IT、NO 超阈值，2014 FAT 六国与 D_GE4 三国超阈值（L81）。2014 五国全单元格 b 旗标，2024 无（L83）。2024 FAT 部门内少于 10 起致死的国家数范围 8/18（F）至 14/15（O）（L117）"),
    ("14c", "随访时间概述", "§2.1 L39, §2.2 L55, §3.1 L81, §3.5 L109, §3.6 L117", "Reported",
     "研究为非平衡的两年横断面（2014 与 2024），31 国，非随访研究。2014 年英国在主样本，2024 年英国无行。主趋势样本剔除 2014 带 b 旗标五国后 D_GE4 23 国与 FAT 17 国（L55），无限定共同面板 27 与 19 国。部门层 D_GE4 21 个部门 n = 13 至 28，FAT 11 个部门 n = 10 至 20（L109、L117）"),
    ("15", "报告结局事件数或汇总测量", "§3.1–3.8 L81–143, Tables 1–8 L224–627", "Reported",
     "报告样本计数与报告完整度（Table 1、L81–83）、2024 与 2014 国家构成中位与区间（Table 2、L87–91）、同国年 FAT 减 D_GE4 差与 Wilcoxon 与置换与符号检验及 BH q（Table 3、L95–97）、2014 至 2024 配对变化（Table 4 与 Table 4B、L103–105）、部门层 D_GE4 与 FAT 构成与配对差（Tables 5–6、L109–123）、国家间离散度与 Wilson 区间中位（Table 7、L127–129）与敏感性汇总（Table 8、L133–143）。结局为记录事故的汇总构成份额，不是个体事件计数或发生率（L47、L163）。致死计数以国家与部门层中位与小计数范围报告（L117）"),
    ("16a", "主要结果（含 CI）", "§3.2 L87–91, §3.3 L95–97, §3.4 L103–105, Table 2 L255–325, Table 2B L327–344, Table 3 L346–382, Table 3B L384–401, Table 4B L441–458", "Reported",
     "2024 主样本 D_GE4 INJ010 41.81%（CI 34.29–45.48，n=28）与 FAT INJ120 45.13%（CI 26.59–55.30，n=20）。预先指定 P1：2024 同国年 FAT 减 D_GE4 多处损伤差 +44.75 百分点（Q1 18.67，Q3 54.46，CI 24.89–52.71，17 正 1 负 2 平，Wilcoxon p=0.0002，置换均值 p=0.0001 与中位 p=0.0013，符号检验 p=0.0001，BH q=0.0006）。P2 脑震荡与内部损伤 +19.96 点（CI 15.84–25.78，18/2，p=0.0002，q=0.0006），P3 伤口浅表伤 −38.73 点（CI −44.20 至 −26.62，1/19，p=0.0001，q=0.0006）。TOTAL 分母 +38.76（CI 17.07–50.12）、+18.36（12.90–23.51）、−38.51（−43.56 至 −27.13），q 0.0008 与 0.0009 与 0.0006。S1 2014 年 25 对 +38.34（CI 21.38–42.20，p < 0.0001）、+24.70（14.07–32.25）、−38.05（−41.84 至 −26.35）。主趋势样本 D_GE4 n=23：INJ010 +2.65（CI 0.33–4.73，p=0.0516，q=0.2064），FAT n=17：INJ120 +6.48（CI 0.00–21.37，p=0.0409，q=0.1636），q 均大于 0.05 故仅描述。无限定共同面板 D_GE4 n=27 与 FAT n=19 见 Table 4（L103–105）"),
    ("16b", "类别边界", "§2.1 L41–47, §2.2 L51–55, §2.3 L61–63, §2.4 L67, Table 1 note L253, Table 2 note L325, Table 3 note L382, Table 4 note L439, Table 8 note L627", "Reported",
     "12 个已指明伤害类型 INJ010 至 INJ120 逐项列于 L41，s12 主分母（公式 L45），s13 与 TOTAL 对照分母（L47）。无信息份额、覆盖比与残差份额定义 L47。主样本阈值 0.20（四位小数比较），阈值敏感性 0.10 与 0.05，FAT 计数阈值至少 20 起与至少 10 起（L51）。首位类型规则前两位差至少 5 个百分点才称单一首位（L61）。bootstrap seed 20261225，置换 20,000 次，BH q 族为 12 类与 11 部门（L63）。Table 8 注 L627 写明 S11 EU27 行顺序与外部基准定位，Table 4B 注 L458 写明主趋势样本定义"),
    ("16c", "绝对风险或绝对水平", "§2.1 L47, §3.2 L87–91, §3.3 L95–97, §4 L149, §4 L163", "Reported",
     "报告绝对份额与 bootstrap 95% 区间（Tables 2 至 4）与国家层 Wilson 95% 区间中位（Table 7、L129），并明示计数无就业分母，份额是记录事故构成，不是每名工人的风险或发生率（L47、L149、L163）。计数加权聚合按记录事故数加权而非就业或人口加权（L141）"),
    ("17", "其他分析", "§3.3 L97–99, §3.5 L109–113, §3.6 L117–123, §3.7 L127–129, §3.8 L133–143, Tables 1–8, Table 2B L327, Table 3B L384, Table 4B L441", "Reported",
     "2014 年 S1 重复与部门层 2014 首位（L97、L113），FAT 计数至少 20 起与至少 10 起子集（L99），剔除 b 旗标国家、固定面板、留一国家、剔除 DE、IS、IT、行业筛选口径对照、两年合并谱、计数加权、EU27 基准与无阈值首位规则（L133–143、Table 8），国家间离散度与 Wilson 区间（L127–129、Table 7），s13 与 TOTAL 分母（Table 2B、Table 3B），主趋势样本与无限定共同面板（Table 4B、Table 4）"),
    ("18", "主要发现的总结", "§4. Discussion L149", "Reported",
     "总结 2024 年主样本 D_GE4 记录事故中伤口浅表伤中位 41.81%（TOTAL 39.93%），FAT 多处损伤 45.13%（41.25%）与脑震荡内部损伤 24.68%（22.59%）。同国年 FAT 较 D_GE4 多处损伤高 44.75 点（38.76）、脑震荡高 19.96（18.36）、伤口低 38.73（38.51）点（20 对，p < 0.001）。2014 同向（+38.34、+24.70、−38.05，TOTAL +24.27、+21.39、−32.60）。11 个部门伤口差全负，多处损伤差 7 个 nominal q < 0.05 且注明描述性与小计数（L149）"),
    ("19", "局限性", "§4 L163, §2.5 L73", "Reported",
     "集中列出：生态学汇总不能估计个体风险、职业暴露或因果效应，份额为记录事故构成而非发生率或风险（FAT 一年内死亡与 D_GE4 超过 3 个日历日缺勤定义不同），12 类与 TOTAL 分母不可互换，伤害类型编码含多处损伤可能跨国家不同且 ESAW 编码信效度受质疑（Molinero-Ruiz et al., 2015），主样本排除无信息份额大于 20% 国年且报告质量仅以阈值与敏感性处理未建模，2024 FAT 主样本仅 20 国、部门致死小计数（中位 1 至 13.5 起，最多 14/15 国少于 10 起）与 11 个部门且未作正式部门比较或排名，2014 基线五国 b 旗标与英国无 2024 数据及国家集与报告实践变化，分析未公开注册且带日期分析计划作补充材料（L163、L73）"),
    ("20", "研究结果的可解释性", "§4 L149–161", "Reported",
     "与官方 Statistics Explained 描述（Eurostat, 2025，EU 汇总 2023 年非致死 10 个选定部门）比较并扩展至国家层分布与同国配对差（L149–151），与 FAT 与非致死事故致因与重大事故结局文献（Salminen et al., 1992，Bellamy, 2015）、医院多发伤数据（Aydoğan et al., 2026）、意大利多起致死事故（Manni et al., 2026）比较（L151）。EU27 与国家级中位不可直接比较（2024 D_GE4 INJ010 EU27 30.71% 对国家中位 41.81%，L157）。2014 至 2024 变化给出国家集变化、2014 b 旗标五国与报告完整度改善等制约并明写不主张时间趋势（L155）。中国适用性段说明统计规则、分类与报告口径差异，份额不可外推为中国估计，可迁移的是程序性做法（L161）。安全工程三用途段明示不识别原因、不赋优先级（L159）"),
    ("21", "研究结果的可推广性", "§4 L149, L157, L161, L163, Conclusions L169", "Reported",
     "明示描述性生态学与无就业分母，覆盖 31 国 2014 与 2024 有效数据国年，全行业与 21 个一位 NACE 部门，12 类已指明伤害加 OTH 与 UNK，2024 年主样本 D_GE4 28 国与 FAT 20 国，2014 年 28 与 25 国，部门 FAT 仅 11 个达标部门并基于小计数，结论限定为记录事故的伤害类型构成（L149、L163、L169）"),
    ("22", "资金", "Declarations L173–193, 作者块 L7, L9", "Pending",
     "作者块 L7 与通讯 L9、Ethics L175、Data availability L179 的仓库链接、Code availability L181、Competing interest L183、Funding L185、CRediT L187、Acknowledgements L189 与 AI 使用披露 L191 共 10 处仍为方括号空白。Consent L177 为 Not applicable，Reporting guideline L193 已填 STROBE 并写明 completed checklist is provided as a supplement。投稿版按稿件事实统一填写后转 Reported"),
]

check(len(ROWS) == 34, f"rows {len(ROWS)} != 34")
expected_ids = ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10",
                "11", "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c",
                "14a", "14b", "14c", "15", "16a", "16b", "16c", "17", "18",
                "19", "20", "21", "22"]
check([r[0] for r in ROWS] == expected_ids, "row ids mismatch")
st = [r[3] for r in ROWS]
check(st.count("Reported") == 32, f"Reported {st.count('Reported')} != 32")
check(st.count("Pending") == 1, f"Pending {st.count('Pending')} != 1")
check(st.count("N/A") == 1, f"N/A {st.count('N/A')} != 1")
check(ROWS[expected_ids.index("6b")][3] == "N/A", "6b not N/A")
check(ROWS[expected_ids.index("22")][3] == "Pending", "22 not Pending")

if fails:
    for f in fails:
        print("FAIL:", f)
    raise SystemExit(1)

lines = []
lines.append("# STROBE checklist · Eurostat ESAW sector-by-injury-type composition manuscript v0.3")
lines.append("")
lines.append("> 2026-12-25｜对应稿件 `Manuscript_draft_v0.3.md`（645 行，98,111 字符，8 张主表加 Table 2B、3B、4B 共 11 个表题，5 图注，20 条文献，摘要 196 词）｜状态说明：Reported = 已写，Partial = 部分写或欠完整，Pending = 留待投稿版填写（作者声明留空），N/A = 不适用")
lines.append("> 依据：STROBE Statement（von Elm E, et al. Lancet 2007, 370:1453–1457，稿件参考文献第 19 条），按观察性研究合并清单 22 个编号项展开 34 个子项（含 12 项统计方法 5 子项、13 项参加者 3 子项、14 项描述性数据 3 子项、16 项主结果 3 子项）。本稿为 Eurostat ESAW hsw_n2_07 公开汇总统计的生态学国家-年-部门描述（观察单位为国家、国家-年与国家-年-部门，结局 = 记录事故在 12 个已指明伤害类型中的构成份额，主分母为 12 类合计 s12 并与官方报告合计 TOTAL 并列作为双主分母，主样本为无信息份额不高于 20% 的有效国年）。")
lines.append("> 本表为报告完整性核查，供报告条目查对使用，统计结论以稿件、数据与门禁记录为准。")
lines.append("")
lines.append("| # | STROBE 条目 | 稿件位置 | 状态 | 说明 |")
lines.append("|---|---|---|---|---|")
for rid, item, loc, status, note in ROWS:
    lines.append(f"| {rid} | {item} | {loc} | {status} | {note} |")
lines.append("")
lines.append("## 汇总")
lines.append("")
lines.append("| 状态 | 条数 | 条目 |")
lines.append("|---|---:|---|")
lines.append("| Reported | 32 | 1a 1b 2 3 4 5 6a 7 8 9 10 11 12a 12b 12c 12d 12e 13a 13b 13c 14a 14b 14c 15 16a 16b 16c 17 18 19 20 21 |")
lines.append("| Partial | 0 | 无 |")
lines.append("| Pending | 1 | 22（作者块与声明留空，待投稿版填写） |")
lines.append("| N/A | 1 | 6b（非配对设计） |")
lines.append("")
lines.append("说明：34 个展开子项中 Reported 32、Partial 0、Pending 1、N/A 1。核对依据：`Manuscript_draft_v0.3.md` 645 行（98,111 字符 / 98,616 字节，摘要 196 词，11 个表题（Table 1 至 Table 8 加 Table 2B、3B、4B），5 条图注，20 条文献），行号由 `verify_strobe_v03.py` 断言。Table 1 L224–253、Table 2 L255–325、Table 2B L327–344、Table 3 L346–382、Table 3B L384–401、Table 4 L403–439、Table 4B L441–458、Table 5 L460–514、Table 6 L516–550、Table 7 L552–605、Table 8 L607–627，Figure legends L633、L635、L637、L639、L641，References L199–218（20 条，含 STROBE 的 von Elm et al., 2007 第 19 条），Declarations L173–193。图件 `figures/` 含 Figure 1 至 Figure 5 各 600 dpi PNG 与 TIFF、5 个源数据 CSV、`figure_captions.md`、`figure_sources.json`、`verify_figures.json`（164 项检查 0 失败）、`make_figures.py` 与 `verify_figures.py`。阶段 2 `阶段2-Eurostat伤害类型行业/` 含 `injury_industry_panel.csv`（1,364 行 × 61 列）、`results_stage2.json`（34 项断言 0 失败）、`results_stage2_build.json`（72 项断言 0 失败）、`数据字典.md` 与 `分析计划.md`（带日期 2026-12-25，稿件 L59 称作为补充材料提供）。阶段 3 含 `results_v02_addendum.json`（`addendum_v02.py` 91 项断言 0 失败）、`make_v03.py`（12 处替换 0 失败）、`check_numbers_v03.py`（FAILS 0，abstract_words=196 references=20）与 `门禁核验_v0.3.md`（writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS AI 率 58.5 low、paper_quality_gate PASS 100/100）。补充表（分部门与国别全量数据）尚未落盘（L53、L179 将在投稿版生成），列为下一步。")
lines.append("")
lines.append("## v0.2 修订在本清单的对应更新")
lines.append("")
lines.append("- 对应 `对抗自审_v01.md` 主审 Reject 的 P0 四项、P1 五项与 P2 四项，已在 1b、4、5、6a、7、9、10、12c、12e、13a、13b、14a、16a、16b、17、19、20 各项写入 v0.2 口径：目标刊由 PSEP 改为《中国安全生产科学技术》，s12 与 TOTAL 列为双主分母并新增 Table 2B 与 Table 3B，行业层 FAT 降级为描述性并删除预防优先表述，主趋势分析剔除 2014 b 旗标五国并新增 Table 4B，摘要改写为多处损伤差 7 个行业 nominal q < 0.05 并注明描述性，删除行业排序断言，补过程安全变量衔接句与阈值化局限，并更正 v0.1 事实错值（lt10 范围 O 14/15、F 8/18）。")
lines.append("- 未改阶段 1 与阶段 2 原数据与原结果、表 1 至表 8 数值、图件源数据、文献 1 至 20、补充材料、投稿台账与投稿锁。")
lines.append("")
lines.append("## v0.3 修订在本清单的对应更新")
lines.append("")
lines.append("- 对应 `对抗自审_v02.md` 主审 Minor revision 的 P1-new-1、P1-new-2、P2-new-1 与 P2-1（EU27 基准定位）：P1-new-1 摘要与 §4 首段及 §3.6 P5 段把 q < 0.05 改为 nominal q < 0.05 并保留描述性说明（1b、16a、18）。P1-new-2 §3.5 去掉 highest 与 lowest 排序式措辞并补写 no formal between-section comparison or ranking was performed（12b、12c、17）。P2-new-1 §4 新增中国适用性与普适性段（19、20、21）。P2-1 §3.8 与 Table 8 注写明 EU27_2020 为报告国人口加权汇总、不是国家层观测也不是国家层设计的分析单元，仅作同分母外部基准（12d、14a、16b）。")
lines.append("- 未改阶段 1 与阶段 2 原数据与原结果、表 1 至表 8 与 Table 2B、3B、4B 数值、图件源文件、文献 1 至 20、投稿台账与投稿锁。")
lines.append("")
lines.append("## 后续步骤")
lines.append("")
lines.append("- STROBE_checklist_v0.3.md 已完成 v0.3 对齐（2026-12-25，34 子项 Reported 32、Pending 1、N/A 1，`verify_strobe_v03.py` 断言通过）。下一步：公开仓库首建（按 v0.3，含稿件与脚本与结果与图件）、按《中国安全生产科学技术》写中文投稿稿并检索核验 2 至 3 条本刊自引、生成补充表、排版、门 A 逐页目检、门 C、复核在投锁后投稿。")
lines.append("- Eurostat Statistics Explained 站点 2026-12-23 至 2027-01-04 停机，官方产品原文与 2023 年具体数值留待恢复后补核，稿件 L27 与参考文献 8 仅作定性引用。")

out_text = "\n".join(lines) + "\n"
io.open(OUT, "w", encoding="utf-8", newline="\n").write(out_text)

# post-write checks on the written file
st_text = io.open(OUT, encoding="utf-8").read()
rows = [l for l in st_text.splitlines() if re.match(r"^\| \d+[a-e]? \|", l)]
check(len(rows) == 34, f"written rows {len(rows)}")
check("| Reported | 32 |" in st_text and "| Pending | 1 |" in st_text and "| N/A | 1 |" in st_text,
      "summary table mismatch")
check("Manuscript_draft_v0.3.md" in st_text, "manuscript name missing")
for bad in ["；", "“", "”", "——", "……"]:
    check(bad not in st_text, f"forbidden punctuation present: {bad!r}")

if fails:
    for f in fails:
        print("FAIL:", f)
    raise SystemExit(1)

import hashlib
import json

meta = {
    "file": "STROBE_checklist_v0.3.md",
    "manuscript": "Manuscript_draft_v0.3.md",
    "manuscript_lines": 645,
    "manuscript_chars": 98111,
    "manuscript_bytes": 98616,
    "abstract_words": 196,
    "references": 20,
    "table_titles": 11,
    "figure_legends": 5,
    "rows": 34,
    "reported": 32,
    "partial": 0,
    "pending": 1,
    "na": 1,
    "chars": len(st_text),
    "bytes": len(st_text.encode("utf-8")),
    "sha256": hashlib.sha256(st_text.encode("utf-8")).hexdigest(),
}
with io.open(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round012_injury_industry\make_strobe_v03_check.json",
             "w", encoding="utf-8") as fh:
    json.dump(meta, fh, ensure_ascii=False, indent=2)

print("OK", os.path.basename(OUT), "rows=34 reported=32 pending=1 na=1",
      "chars=", len(st_text), "bytes=", len(st_text.encode("utf-8")))
