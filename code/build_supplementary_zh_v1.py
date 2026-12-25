# -*- coding: utf-8 -*-
"""round-012 候选 1 · 中文投稿稿 v1 补充材料生成器（拟投《中国安全生产科学技术》）。

只读阶段 2 `injury_industry_panel.csv`、`results_stage2.json`、`分析计划.md`、
阶段 3 `results_v02_addendum.json` 与 `figures/`，生成 `补充材料/` 下：
  补充表S1 至 补充表S8（Markdown）
  补充图S1 与 补充图S2（TIF + PNG 拷贝）与 `补充图注.md`
  `补充材料清单.md`
并为 S4 的无限定共同面板 TOTAL 分母配对变化调用阶段 2 `analysis.py` 统计函数复算，
结果落盘 `results_supp_s4_unrestricted_total.json`（不改阶段 2 任何文件）。

所有写入前均做断言：样本数、分母、主样本与关键数值逐项与阶段 2 / 附加结果一致。
输出 `build_supplementary_zh_v1_check.json`。
"""
import csv
import hashlib
import json
import shutil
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

CATS = A.CATS
CN = {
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
SEC = {
    "A": "农林渔业", "B": "采矿与采石", "C": "制造业", "D": "电力、燃气、蒸汽与空调供应",
    "E": "供水、污水、废物管理与修复", "F": "建筑业", "G": "批发零售及机动车辆维修",
    "H": "运输与仓储", "I": "住宿与餐饮", "J": "信息与通信", "K": "金融与保险",
    "L": "房地产业", "M": "专业、科学与技术", "N": "行政与支持服务",
    "O": "公共管理与国防", "P": "教育", "Q": "卫生与社会工作",
    "R": "艺术、娱乐与休闲", "S": "其他服务", "T": "住户活动", "U": "国际组织活动",
}
CHECKS = []


def ok(cond, name):
    CHECKS.append([name, bool(cond)])
    if not cond:
        raise AssertionError("FAILED: " + name)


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


def qrange(q1, q3):
    return f"{pct(q1)}–{pct(q3)}"


def ci_str(ci):
    return f"{spct(ci[0])}至{spct(ci[1])}"


def qrange_signed(q1, q3):
    return f"{spct(q1)}–{spct(q3)}"


def p_str(p):
    if p is None:
        return "—"
    return "<0.0001" if p < 0.0001 else f"{p:.4f}"


def q_str(q):
    if q is None:
        return "—"
    return "<0.0001" if q < 0.0001 else f"{q:.4f}"


def yn(v):
    return "是" if v else "否"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ----------------------------------------------------------------------------
# S4 复算：无限定共同面板（2014 与 2024 均入主样本）TOTAL 分母配对变化
# ----------------------------------------------------------------------------
rows = A.load_panel()
s4_total = {}
for sev in A.SEVS:
    r14 = A.main_rows(rows, 2014, sev)
    r24 = A.main_rows(rows, 2024, sev)
    ps_t = A.paired_stats(r14, r24, sev, sev, "total", with_tests=True, with_ci=True, seed=A.SEED)
    ps_s = A.paired_stats(r14, r24, sev, sev, "s12", with_tests=True, with_ci=True, seed=A.SEED)
    rec = {"n_pairs": ps_t["n_pairs"], "countries": ps_t["countries"]}
    for c in CATS:
        rec[c] = {k: ps_t[c][k] for k in ("n", "median", "q1", "q3", "n_up", "n_down", "n_zero",
                                          "ci95", "wilcoxon", "q_wilcoxon_bh")}
    s4_total[sev] = rec
    # 复算 s12 必须与阶段 2 change_2014_2024 一致
    s2c = D["change_2014_2024"][sev]
    ok(ps_s["n_pairs"] == s2c["n_pairs"], f"S4 s12 n_pairs {sev} matches stage2")
    for c in CATS:
        ok(abs(ps_s[c]["median"] - s2c[c]["median"]) < 1e-9,
           f"S4 s12 median {sev} {c} matches stage2")
    for c in CATS:
        ok(ps_t["countries"] == s2c["countries"], f"S4 TOTAL countries {sev} match s12")

ok(s4_total["D_GE4"]["n_pairs"] == 27, "S4 TOTAL D_GE4 n_pairs == 27")
ok(s4_total["FAT"]["n_pairs"] == 19, "S4 TOTAL FAT n_pairs == 19")

S4_JSON = S3 / "results_supp_s4_unrestricted_total.json"
S4_JSON.write_text(json.dumps({
    "meta": {
        "round": "round-012", "candidate": "hsw_n2_07", "seed": A.SEED, "B": A.B,
        "source_panel": str(S2 / "injury_industry_panel.csv"),
        "source_analysis": str(S2 / "analysis.py"),
        "purpose": "S4 addendum: unrestricted common-panel (2014 and 2024 both in main sample) "
                   "within-country paired change under the reported-total (TOTAL) denominator",
        "denominator": "TOTAL",
    },
    "trend_unrestricted_common_panel_TOTAL": s4_total,
    "assertions": {"n_checks": len(CHECKS), "violations": [c for c in CHECKS if not c[1]]},
}, ensure_ascii=False, indent=1), encoding="utf-8")

OUT.mkdir(exist_ok=True)
files = {}

# ----------------------------------------------------------------------------
# 补充表 S1
# ----------------------------------------------------------------------------
with open(S2 / "injury_industry_panel.csv", encoding="utf-8-sig") as f:
    panel = list(csv.DictReader(f))
for r in panel:
    for k in list(r):
        if k in A.INT_FIELDS:
            r[k] = int(r[k]) if r[k] != "" else None
        elif k not in A.STR_FIELDS:
            r[k] = float(r[k]) if r[k] != "" else None

r24_all = [r for r in panel if r["year"] == 2024 and r["nace"] == "TOTAL"]
r24 = sorted([r for r in r24_all if r["has_data"] == 1], key=lambda x: x["geo"])
no_data = [r for r in r24_all if r["has_data"] == 0]
ok(len(r24) == 30, "S1 2024 TOTAL rows with data == 30")
ok(len(no_data) == 1 and no_data[0]["geo"] == "UK", "S1 UK is the only no-data row in 2024")
ok(all(r["cy_flag_b_ge4"] == 0 and r["cy_flag_b_fat"] == 0 for r in r24),
   "S1 no break-in-series flag in 2024")

sf24_ge4 = D["sample_flow"]["by_year_sev"]["2024_D_GE4"]
sf24_fat = D["sample_flow"]["by_year_sev"]["2024_FAT"]

ge4_valid = [r for r in r24 if r["valid_ge4"] == 1]
ge4_main = [r for r in ge4_valid if r["main_ge4"] == 1]
ge4_thr10 = [r for r in ge4_valid if r["nsp_ge4"] is not None and r["nsp_ge4"] <= 0.10 + 1e-12]
ge4_thr5 = [r for r in ge4_valid if r["nsp_ge4"] is not None and r["nsp_ge4"] <= 0.05 + 1e-12]
ok(len(ge4_valid) == sf24_ge4["valid"] == 30, "S1 D_GE4 valid 30")
ok(len(ge4_main) == sf24_ge4["main"] == 28, "S1 D_GE4 main 28")
ok(len(ge4_thr10) == sf24_ge4["thr10"] == 26, "S1 D_GE4 thr10 26")
ok(len(ge4_thr5) == sf24_ge4["thr5"] == 25, "S1 D_GE4 thr5 25")
ok(sorted(r["geo"] for r in ge4_main) == sf24_ge4["main_countries"], "S1 D_GE4 main list")

fat_valid = [r for r in r24 if r["valid_fat"] == 1]
fat_main = [r for r in fat_valid if r["main_fat"] == 1]
fat_thr10 = [r for r in fat_valid if r["nsp_fat"] is not None and r["nsp_fat"] <= 0.10 + 1e-12]
fat_thr5 = [r for r in fat_valid if r["nsp_fat"] is not None and r["nsp_fat"] <= 0.05 + 1e-12]
fat_ge20 = [r for r in fat_main if r["t_fat"] is not None and r["t_fat"] >= 20]
fat_ge10 = [r for r in fat_main if r["t_fat"] is not None and r["t_fat"] >= 10]
ok(len(fat_valid) == sf24_fat["valid"] == 28, "S1 FAT valid 28")
ok(len(fat_main) == sf24_fat["main"] == 20, "S1 FAT main 20")
ok(len(fat_thr10) == sf24_fat["thr10"] == 19, "S1 FAT thr10 19")
ok(len(fat_thr5) == sf24_fat["thr5"] == 14, "S1 FAT thr5 14")
ok(len(fat_ge20) == sf24_fat["fat_ge20"] == 15, "S1 FAT ge20 15")
ok(len(fat_ge10) == sf24_fat["fat_ge10"] == 17, "S1 FAT ge10 17")
ok(sorted(r["geo"] for r in fat_main) == sf24_fat["main_countries"], "S1 FAT main list")
ok(sorted(r["geo"] for r in r24 if r["valid_fat"] == 0) == ["IE", "LU"], "S1 FAT invalid IE, LU")


def s1_reason(r, tag):
    valid = r["valid_" + tag]
    main = r["main_" + tag]
    nsp = r["nsp_" + tag]
    if valid != 1:
        if r["s12_" + tag] == 0:
            if r["unk_" + tag] == r["t_" + tag]:
                return "无效（12类合计为0，全部为UNK）"
            if r["oth_" + tag] == r["t_" + tag]:
                return "无效（12类合计为0，全部为OTH）"
        return "无效（12类合计为0）"
    if main != 1:
        return f"UNK份额{pct(nsp)}%>20%"
    return "—"


s1 = []
s1.append("# 补充表S1 2024年国家主样本名单与排除情况（含未指明份额）")
s1.append("")
s1.append("**Supplementary Table S1** National main-sample lists and exclusions with unspecified injury type shares, 2024")
s1.append("")
s1.append("> 数据源：阶段2 `injury_industry_panel.csv`（2024年 TOTAL 行）与 `results_stage2.json` 的 `sample_flow.by_year_sev`。有效国家年指上报总数大于0且12类已分类伤害合计大于0。主样本指有效且未指明伤害类型（UNK）占上报总数份额不超过20%的国家年。阈值列在有效国家年中按UNK份额不超过10%与不超过5%判定，致死计数门槛列在主样本中按致死事故总数至少20起与至少10起判定。")
s1.append("")
s1.append("## Panel A. 2024年D_GE4（非致死，缺勤超过3个日历日）")
s1.append("")
s1.append(f"有数据{sf24_ge4['has_total']}国，有效{len(ge4_valid)}国，主样本{len(ge4_main)}国，UNK不超过10%为{len(ge4_thr10)}国，UNK不超过5%为{len(ge4_thr5)}国。排除国家为" +
          "、".join(sorted(r["geo"] for r in r24 if r["main_ge4"] != 1)) + "（UNK份额超过20%）。")
s1.append("")
s1.append("| 国家 | 上报总数TOTAL | 未指明UNK | UNK份额% | 有效 | 主样本（≤20%） | UNK≤10% | UNK≤5% | 排除原因 |")
s1.append("|---|---|---|---|---|---|---|---|---|")
for r in r24:
    t10 = yn(r["valid_ge4"] == 1 and r["nsp_ge4"] is not None and r["nsp_ge4"] <= 0.10 + 1e-12)
    t5 = yn(r["valid_ge4"] == 1 and r["nsp_ge4"] is not None and r["nsp_ge4"] <= 0.05 + 1e-12)
    if r["valid_ge4"] != 1:
        t10 = t5 = "—"
    s1.append(f"| {r['geo']} | {int(round(r['t_ge4'])) if r['t_ge4'] is not None else '—'} | "
              f"{int(round(r['unk_ge4'])) if r['unk_ge4'] is not None else '—'} | "
              f"{pct(r['nsp_ge4']) if r['nsp_ge4'] is not None else '—'} | "
              f"{yn(r['valid_ge4'])} | {yn(r['main_ge4'])} | {t10} | {t5} | {s1_reason(r, 'ge4')} |")
s1.append("")
s1.append("## Panel B. 2024年FAT（致死）")
s1.append("")
s1.append(f"有数据{sf24_fat['has_total']}国，有效{len(fat_valid)}国，主样本{len(fat_main)}国，UNK不超过10%为{len(fat_thr10)}国，UNK不超过5%为{len(fat_thr5)}国，致死至少20起为{len(fat_ge20)}国，致死至少10起为{len(fat_ge10)}国。")
s1.append("")
s1.append("| 国家 | 上报总数TOTAL | 未指明UNK | UNK份额% | 有效 | 主样本（≤20%） | UNK≤10% | UNK≤5% | 致死≥20起 | 致死≥10起 | 排除原因 |")
s1.append("|---|---|---|---|---|---|---|---|---|---|---|")
for r in r24:
    t10 = yn(r["valid_fat"] == 1 and r["nsp_fat"] is not None and r["nsp_fat"] <= 0.10 + 1e-12)
    t5 = yn(r["valid_fat"] == 1 and r["nsp_fat"] is not None and r["nsp_fat"] <= 0.05 + 1e-12)
    if r["valid_fat"] != 1:
        t10 = t5 = "—"
    g20 = r["main_fat"] == 1 and r["t_fat"] is not None and r["t_fat"] >= 20
    g10 = r["main_fat"] == 1 and r["t_fat"] is not None and r["t_fat"] >= 10
    s1.append(f"| {r['geo']} | {int(round(r['t_fat'])) if r['t_fat'] is not None else '—'} | "
              f"{int(round(r['unk_fat'])) if r['unk_fat'] is not None else '—'} | "
              f"{pct(r['nsp_fat']) if r['nsp_fat'] is not None else '—'} | "
              f"{yn(r['valid_fat'])} | {yn(r['main_fat'])} | {t10} | {t5} | "
              f"{yn(g20) if r['main_fat'] == 1 else '—'} | {yn(g10) if r['main_fat'] == 1 else '—'} | "
              f"{s1_reason(r, 'fat')} |")
s1.append("")
s1.append("注：英国（UK）2024年无数据（22个行业行缺失），未列入表内。2024年全部国家年无断序列旗标（b）。2024年FAT的IE（29起，全部为未指明伤害类型）与LU（4起，全部为其他明确类型）因12类已分类伤害合计为0而无效，在样本流单列。")
s1.append("")
files["S1"] = OUT / "补充表S1_2024年国家主样本名单与排除情况.md"
files["S1"].write_text("\n".join(s1), encoding="utf-8")

# ----------------------------------------------------------------------------
# 补充表 S2
# ----------------------------------------------------------------------------
comp14 = {sev: ADD["composition_by_denominator"]["2014_" + sev] for sev in A.SEVS}
ok(comp14["D_GE4"]["s12"]["INJ010"]["n"] == 28, "S2 2014 D_GE4 n 28")
ok(comp14["FAT"]["s12"]["INJ010"]["n"] == 25, "S2 2014 FAT n 25")
s2 = []
s2.append("# 补充表S2 2014年国家层面伤害类型构成中位份额与上报总数分母对照")
s2.append("")
s2.append("**Supplementary Table S2** National injury type composition in 2014 under the 12-type sum (s12) and the reported total (TOTAL) denominators")
s2.append("")
s2.append("> 数据源：阶段3 `results_v02_addendum.json` 的 `composition_by_denominator`。主分母s12为12类已分类伤害合计，TOTAL分母为官方上报总数（含其他明确类型OTH与未指明UNK）。2014年国家主样本为D_GE4 28国（n=28）与FAT 25国（n=25），按UNK占TOTAL不超过20%筛选。数值为各国家份额在样本国家间的中位数，括号内为四分位间距。")
s2.append("")
s2.append("| 代码 | 伤害类型 | D_GE4 s12中位（Q1–Q3） | D_GE4 TOTAL中位（Q1–Q3） | FAT s12中位（Q1–Q3） | FAT TOTAL中位（Q1–Q3） |")
s2.append("|---|---|---|---|---|---|")
order14 = sorted(CATS, key=lambda c: comp14["D_GE4"]["s12"][c]["median"], reverse=True)
for c in order14:
    g12, gt = comp14["D_GE4"]["s12"][c], comp14["D_GE4"]["total"][c]
    f12, ft = comp14["FAT"]["s12"][c], comp14["FAT"]["total"][c]
    s2.append(f"| {c} | {CN[c]} | {pct(g12['median'])}（{qrange(g12['q1'], g12['q3'])}） | "
              f"{pct(gt['median'])}（{qrange(gt['q1'], gt['q3'])}） | "
              f"{pct(f12['median'])}（{qrange(f12['q1'], f12['q3'])}） | "
              f"{pct(ft['median'])}（{qrange(ft['q1'], ft['q3'])}） |")
s2.append("")
s2.append("注：D_GE4为缺勤超过3个日历日的非致死事故，FAT为致死事故。表中按2014年D_GE4主分母s12中位份额从高到低排序。与正文表2的2024年数值不可互换分母。")
s2.append("")
files["S2"] = OUT / "补充表S2_2014年国家层面伤害类型构成中位份额与TOTAL分母对照.md"
files["S2"].write_text("\n".join(s2), encoding="utf-8")

# ----------------------------------------------------------------------------
# 补充表 S3
# ----------------------------------------------------------------------------
disp = D["dispersion"]
ws = D["wilson_2024_fat_summary"]
s3 = []
s3.append("# 补充表S3 2024年国家间离散度与FAT国家层Wilson 95%区间汇总")
s3.append("")
s3.append("**Supplementary Table S3** Between-country dispersion and fatal-count Wilson 95% interval summary in 2024")
s3.append("")
s3.append("> 数据源：阶段2 `results_stage2.json` 的 `dispersion` 与 `wilson_2024_fat_summary`。离散度为国家主样本中各国份额的中位数、四分位间距、最低与最高国家及极差。Wilson区间为国家层精确二项95%区间，按国家计算后汇总为下界与上界的中位数。")
s3.append("")
for key, title in [("2024_D_GE4", "Panel A. 2024年D_GE4（n=28）"), ("2024_FAT", "Panel B. 2024年FAT（n=20）")]:
    rec = disp[key]
    n_show = rec["INJ010"]["n"]
    s3.append("## " + title)
    s3.append("")
    s3.append("| 代码 | 伤害类型 | n | 中位份额% | Q1–Q3 | IQR（百分点） | 最低（国家） | 最高（国家） | 极差（百分点） |")
    s3.append("|---|---|---|---|---|---|---|---|---|")
    for c in sorted(CATS, key=lambda x: rec[x]["median"], reverse=True):
        v = rec[c]
        s3.append(f"| {c} | {CN[c]} | {v['n']} | {pct(v['median'])} | {qrange(v['q1'], v['q3'])} | "
                  f"{pct(v['iqr_pp'])} | {pct(v['min'])}（{v['min_geo']}） | {pct(v['max'])}（{v['max_geo']}） | "
                  f"{pct(v['range_pp'])} |")
    s3.append("")
s3.append("## Panel C. 2024年FAT国家层Wilson 95%区间中位数汇总")
s3.append("")
s3.append("| 代码 | 伤害类型 | 区间下界中位% | 区间上界中位% | 国家数 |")
s3.append("|---|---|---|---|---|")
for c in sorted(CATS, key=lambda x: (ws[x]["lo_median"], ws[x]["hi_median"]), reverse=True):
    v = ws[c]
    s3.append(f"| {c} | {CN[c]} | {pct(v['lo_median'])} | {pct(v['hi_median'])} | {v['n']} |")
s3.append("")
s3.append("注：主分母为12类已分类伤害合计（s12），样本为UNK不超过20%的2024年国家主样本。IQR与极差单位为百分点。Wilson 95%区间以各国各类伤害计数除以该国该类有效分母（s12）计算，再取国家间下界与上界的中位数。")
s3.append("")
ok(disp["2024_D_GE4"]["INJ010"]["n"] == 28, "S3 2024 D_GE4 n 28")
ok(disp["2024_FAT"]["INJ120"]["n"] == 20, "S3 2024 FAT n 20")
ok(ws["INJ120"]["n"] == 20, "S3 Wilson n 20")
files["S3"] = OUT / "补充表S3_2024年国家间离散度与FAT国家层Wilson区间汇总.md"
files["S3"].write_text("\n".join(s3), encoding="utf-8")

# ----------------------------------------------------------------------------
# 补充表 S4
# ----------------------------------------------------------------------------
s4 = []
s4.append("# 补充表S4 无限定共同面板2014至2024年配对变化（含上报总数分母）")
s4.append("")
s4.append("**Supplementary Table S4** Within-country paired change from 2014 to 2024 in the unrestricted common panel, including the reported-total denominator")
s4.append("")
s4.append("> 数据源：主分母s12结果取阶段2 `results_stage2.json` 的 `change_2014_2024`，TOTAL分母结果由本目录 `results_supp_s4_unrestricted_total.json` 提供（只读阶段2面板并复用 `analysis.py` 统计函数复算，种子20261225，bootstrap 2,000次）。无限定共同面板指2014与2024年均进入主样本的国家（D_GE4 27国，FAT 19国），未剔除2014年断序列旗标国家。变化为2024年份额减2014年份额，单位为百分点。")
s4.append("")


def s4_panel(title, rec, n_note):
    out = ["## " + title, "",
           f"样本为{n_note}。", "",
           "| 代码 | 伤害类型 | 中位变化 | Q1–Q3 | 95%CI | 升/降/平 | Wilcoxon p | BH q |",
           "|---|---|---|---|---|---|---|---|"]
    for c in CATS:
        v = rec[c]
        out.append(f"| {c} | {CN[c]} | {spct(v['median'])} | {qrange_signed(v['q1'], v['q3'])} | {ci_str(v['ci95'])} | "
                   f"{v['n_up']}/{v['n_down']}/{v['n_zero']} | {p_str(v['wilcoxon']['p_two_sided'])} | "
                   f"{q_str(v['q_wilcoxon_bh'])} |")
    out.append("")
    return out


for sev, sev_cn in [("D_GE4", "D_GE4"), ("FAT", "FAT")]:
    rec12 = D["change_2014_2024"][sev]
    n12 = rec12["n_pairs"]
    if sev == "D_GE4":
        ok(n12 == 27, "S4 D_GE4 s12 n 27")
    else:
        ok(n12 == 19, "S4 FAT s12 n 19")
    s4 += s4_panel(f"Panel {('A' if sev == 'D_GE4' else 'C')}. {sev_cn} 主分母s12（n={n12}）",
                   rec12, f"{sev_cn} 主分母s12的无限定共同面板（n={n12}）")
    s4 += s4_panel(f"Panel {('B' if sev == 'D_GE4' else 'D')}. {sev_cn} 上报总数TOTAL（n={s4_total[sev]['n_pairs']}）",
                   s4_total[sev], f"{sev_cn} TOTAL分母的无限定共同面板（n={s4_total[sev]['n_pairs']}）")

rest = ADD["trend_restricted_bflag"]
ok(rest["D_GE4_total"]["n_pairs"] == 23, "S4 restricted TOTAL D_GE4 n 23")
ok(rest["FAT_total"]["n_pairs"] == 17, "S4 restricted TOTAL FAT n 17")
s4.append("## Panel E. 对照：主趋势样本TOTAL分母（剔除2014年断序列旗标五国）")
s4.append("")
s4.append("主趋势样本指2014年无断序列旗标且两年均入主样本的国家，D_GE4 n=23，FAT n=17。该面板与正文表4注列出的上报总数分母数值对应。")
s4.append("")
s4.append("| 代码 | 伤害类型 | D_GE4中位变化 | D_GE4 95%CI | D_GE4升/降/平 | D_GE4 BH q | FAT中位变化 | FAT 95%CI | FAT升/降/平 | FAT BH q |")
s4.append("|---|---|---|---|---|---|---|---|---|---|")
for c in CATS:
    g, f = rest["D_GE4_total"][c], rest["FAT_total"][c]
    s4.append(f"| {c} | {CN[c]} | {spct(g['median'])} | {ci_str(g['ci95'])} | "
              f"{g['n_up']}/{g['n_down']}/{g['n_zero']} | {q_str(g['q_wilcoxon_bh'])} | "
              f"{spct(f['median'])} | {ci_str(f['ci95'])} | "
              f"{f['n_up']}/{f['n_down']}/{f['n_zero']} | {q_str(f['q_wilcoxon_bh'])} |")
s4.append("")
s4.append("注：升/降/平为2024年份额高于、低于与等于2014年份额的国家数。95%CI为按国家整群bootstrap 95%百分位区间（2,000次，种子20261225）。BH q在同一12类家族内由双侧Wilcoxon p计算。TOTAL分母含其他明确类型OTH与未指明UNK，与主分母s12不可互换。")
s4.append("")
files["S4"] = OUT / "补充表S4_无限定共同面板2014至2024年配对变化.md"
files["S4"].write_text("\n".join(s4), encoding="utf-8")

# ----------------------------------------------------------------------------
# 补充表 S5
# ----------------------------------------------------------------------------
s = D["sensitivity"]
pk = s["denominator"]["paired_key"]
pt = ADD["paired_total_denominator"]


def tri_med(rec):
    return f"{spct(rec['INJ120']['median'])}、{spct(rec['INJ050']['median'])}、{spct(rec['INJ010']['median'])}"


def tri_n(rec):
    return f"{spct(rec['INJ120']['median'])}、{spct(rec['INJ050']['median'])}、{spct(rec['INJ010']['median'])}"


rows5 = []
# 1 s13
rows5.append(("S1", "替代分母s13（12类加其他明确类型）",
              "2024配对差 +44.75、+19.96、−38.73个百分点（n=20）",
              f"2024 {tri_med(pk['2024']['s13'])}个百分点，2014 {tri_med(pk['2014']['s13'])}个百分点",
              "方向一致，幅度略小"))
# 2 TOTAL
rows5.append(("S2", "替代分母TOTAL（官方上报总数）",
              "同上",
              f"2024 {tri_med(pt['2024'])}个百分点，2014 {tri_med(pt['2014'])}个百分点",
              "方向一致"))
# 3-4 UNK threshold
for i, (key, thr) in enumerate([("2024_thr10", "10%"), ("2024_thr05", "5%")], start=3):
    u = s["unk_threshold"][key]
    p = u["paired_fat_minus_ge4"]
    rows5.append((f"S{i}", f"UNK阈值{thr}", "2024 D_GE4/FAT n=28/20",
                  f"n={u['n_ge4']}/{u['n_fat']}，INJ010中位{pct(u['ge4_medians']['INJ010'])}%，"
                  f"FAT INJ120 {pct(u['fat_medians']['INJ120'])}%，配对差{tri_n(p)}个百分点",
                  "相近" if key == "2024_thr10" else "方向一致，区间更宽"))
# 5-6 FAT count thresholds
for i, (key, thr) in enumerate([("2024_ge20", "20"), ("2024_ge10", "10")], start=5):
    c24 = s["fat_count_threshold"][key]
    c14 = s["fat_count_threshold"][f"2014_ge{thr}"]
    rows5.append((f"S{i}", f"FAT计数≥{thr}（国家层）",
                  "2024配对n=20，P1 +44.75个百分点" if thr == "20" else "同上",
                  f"2024 n={c24['n_fat']}，{tri_med(c24['paired'])}个百分点，2014 n={c14['n_fat']}，{tri_med(c14['paired'])}个百分点",
                  "方向一致"))
# 7 b flag exclusion
b = s["b_flag_2014_exclusion"]
b14 = b["paired_2014_excl_b"]
bcd = b["change_D_GE4_excl_b"]["by_cat"]
bcf = b["change_FAT_excl_b"]["by_cat"]
rows5.append(("S7", "剔除2014年断序列旗标五国（BE、EL、FR、NL、NO）",
              "2014配对n=25，+38.34、+24.70、−38.05个百分点",
              f"2014 n={b14['n_pairs']}，+39.76、{spct(b14['INJ050']['median'])}、{spct(b14['INJ010']['median'])}个百分点，"
              f"D_GE4变化{spct(bcd['INJ010']['median'])}、{spct(bcd['INJ120']['median'])}（INJ010与INJ120），"
              f"FAT变化{spct(bcf['INJ010']['median'])}、{spct(bcf['INJ050']['median'])}、{spct(bcf['INJ120']['median'])}",
              "方向一致"))
# 8 fixed common panel
fx = s["fixed_common_panel"]
g24 = fx["D_GE4"]["medians_2024"]
f24 = fx["FAT"]["medians_2024"]
rows5.append(("S8", "固定共同面板",
              "2024 D_GE4 n=28，INJ010 41.81%",
              f"D_GE4 n={fx['D_GE4']['n_common']}，中位{pct(g24['INJ010'])}%，"
              f"FAT n={fx['FAT']['n_common']}，INJ010 {pct(f24['INJ010'])}%、INJ050 {pct(f24['INJ050'])}%、INJ120 {pct(f24['INJ120'])}%",
              "小幅变化"))
# 9 leave-one-country
lo = s["leave_one_country"]["paired_2024"]
rows5.append(("S9", "留一国家",
              "2024 P1/P2/P3 +44.75、+19.96、−38.73个百分点",
              f"区间 {spct(lo['INJ120']['range'][0])}至{spct(lo['INJ120']['range'][1])}，"
              f"{spct(lo['INJ050']['range'][0])}至{spct(lo['INJ050']['range'][1])}，"
              f"{spct(lo['INJ010']['range'][0])}至{spct(lo['INJ010']['range'][1])}个百分点",
              "稳定"))
# 10 industry filter
fi = s["industry_filter_compare"]
rows5.append(("S10", "行业层筛选口径对照", "行业行主筛选",
              f"D_GE4最大绝对差{pct(fi['D_GE4']['max_abs_diff_INJ010'])}个百分点（INJ010）与"
              f"{pct(fi['D_GE4']['max_abs_diff_INJ120'])}个百分点（INJ120），无首位变化，"
              f"FAT {pct(fi['FAT']['max_abs_diff_INJ010'])}个百分点与{pct(fi['FAT']['max_abs_diff_INJ120'])}个百分点，"
              f"{'、'.join(fi['FAT']['top1_changed'])}行业首位变化",
              "D_GE4稳定，FAT敏感"))
# 11 pooled sector FAT
pool = s["industry_fat_pooled_2014_2024"]
c120 = sum(1 for v in pool.values() if v["top1"] == "INJ120")
c050 = sum(1 for v in pool.values() if v["top1"] == "INJ050")
v120 = [v["INJ120"] for v in pool.values()]
rows5.append(("S11", "两年合并行业FAT谱", "2024年行业FAT中INJ120在7/11个行业居首",
              f"合并计数后INJ120在{c120}/11个行业居首，INJ050在{c050}/11个行业居首，"
              f"INJ120范围{pct(min(v120))}%至{pct(max(v120))}%",
              "转向INJ050"))
# 12 count weighted
cw = s["count_weighted"]
w24 = cw["paired_2024"]
w14 = cw["paired_2014"]
rows5.append(("S12", "计数加权配对均值", "2024等权中位+44.75个百分点（INJ120）",
              f"2024加权{spct(w24['INJ120']['weighted_mean'])}（CI {spct(w24['INJ120']['weighted_ci95'][0])}至{spct(w24['INJ120']['weighted_ci95'][1])}）、"
              f"{spct(w24['INJ050']['weighted_mean'])}（{spct(w24['INJ050']['weighted_ci95'][0])}至{spct(w24['INJ050']['weighted_ci95'][1])}）、"
              f"{spct(w24['INJ010']['weighted_mean'])}（{spct(w24['INJ010']['weighted_ci95'][0])}至{spct(w24['INJ010']['weighted_ci95'][1])}），"
              f"2014 {spct(w14['INJ120']['weighted_mean'])}、{spct(w14['INJ050']['weighted_mean'])}、{spct(w14['INJ010']['weighted_mean'])}",
              "方向一致，幅度较小"))
# 13 EU27
eu = s["eu27_benchmark"]
e24g = eu["2024_D_GE4"]["eu27_share_s12"]
e24f = eu["2024_FAT"]["eu27_share_s12"]
rows5.append(("S13", "EU27_2020基准", "2024国家中位INJ010 41.81%（D_GE4）、INJ120 45.13%（FAT）",
              f"EU27同分母D_GE4 INJ010 {pct(e24g['INJ010'])}%、INJ030 {pct(e24g['INJ030'])}%、"
              f"INJ050 {pct(e24g['INJ050'])}%、INJ120 {pct(e24g['INJ120'])}%，"
              f"FAT INJ010 {pct(e24f['INJ010'])}%、INJ050 {pct(e24f['INJ050'])}%、INJ120 {pct(e24f['INJ120'])}%",
              "汇总值与国家中位不同"))
# 14 leading type valid sample
ls = s["leading_type_allvalid_sensitivity"]
n_lead010 = sum(1 for k, v in D["industry_D_GE4"]["2024"].items() if v["top1"] == "INJ010")
rows5.append(("S14", "全有效样本首位类型规则",
              f"2024 D_GE4 INJ010在{n_lead010}/21个行业居首，并列{'、'.join(ls['D_GE4']['tie_main'])}",
              f"首位变化{'、'.join(ls['D_GE4']['top1_changed'])}，并列{'、'.join(ls['D_GE4']['tie_valid'])}，"
              f"FAT首位变化{'、'.join(ls['FAT']['top1_changed'])}，并列{'、'.join(ls['FAT']['tie_valid'])}",
              "3个行业对阈值敏感"))
# 15 exclude DE IS IT
ex = s["exclude_DE_IS_IT"]
exd, exf = ex["comp_D_GE4"], ex["comp_FAT"]
expp = ex["paired_2024"]
rows5.append(("S15", "剔除DE、IS、IT", "2024 D_GE4 n=28，配对n=20",
              f"D_GE4 n={exd['n']}（INJ010 {pct(exd['medians']['INJ010'])}%），"
              f"FAT n={exf['n']}（INJ120 {pct(exf['medians']['INJ120'])}%），"
              f"配对n={expp['n_pairs']}，{tri_med(expp['by_cat'])}个百分点",
              "小幅变化"))

# 硬断言：与英文表8和正文数值逐项一致
ok(tri_med(pk["2024"]["s13"]) == "+39.15、+19.04、−38.32", "S5 s13 2024 values")
ok(tri_med(pk["2014"]["s13"]) == "+29.30、+22.90、−32.99", "S5 s13 2014 values")
ok(tri_med(pt["2024"]) == "+38.76、+18.36、−38.51", "S5 TOTAL 2024 values")
ok(tri_med(pt["2014"]) == "+24.27、+21.39、−32.60", "S5 TOTAL 2014 values")
ok(s["unk_threshold"]["2024_thr10"]["n_ge4"] == 26 and s["unk_threshold"]["2024_thr10"]["n_fat"] == 19,
   "S5 thr10 n 26/19")
ok(s["unk_threshold"]["2024_thr05"]["n_ge4"] == 25 and s["unk_threshold"]["2024_thr05"]["n_fat"] == 14,
   "S5 thr05 n 25/14")
ok(s["fat_count_threshold"]["2024_ge20"]["n_fat"] == 15 and s["fat_count_threshold"]["2014_ge20"]["n_fat"] == 21,
   "S5 ge20 n 15/21")
ok(s["fat_count_threshold"]["2024_ge10"]["n_fat"] == 17 and s["fat_count_threshold"]["2014_ge10"]["n_fat"] == 22,
   "S5 ge10 n 17/22")
ok(b14["n_pairs"] == 22, "S5 b excl n 22")
ok(abs(b14["INJ120"]["median"] - 0.39763) < 1e-9, "S5 b excl INJ120 +39.76")
ok(abs(bcd["INJ010"]["median"] - 0.026547) < 1e-9, "S5 b excl change D_GE4 INJ010 +2.65")
ok(abs(bcf["INJ120"]["median"] - 0.06482) < 1e-9, "S5 b excl change FAT INJ120 +6.48")
ok(abs(fx["D_GE4"]["medians_2024"]["INJ010"] - 0.418557) < 1e-9, "S5 fixed panel 41.86")
ok(abs(fx["FAT"]["medians_2024"]["INJ120"] - 0.435897) < 1e-9, "S5 fixed panel FAT INJ120 43.59")
ok(spct(lo["INJ120"]["range"][0]) == "+43.06" and spct(lo["INJ120"]["range"][1]) == "+46.44",
   "S5 leave-one ranges INJ120")
ok(abs(fi["FAT"]["max_abs_diff_INJ120"] - 0.166667) < 1e-9, "S5 FAT filter diff 16.67")
ok(c120 == 3 and c050 == 8, "S5 pooled leading counts 3/8")
ok(spct(w24["INJ120"]["weighted_mean"]) == "+37.68", "S5 weighted 2024 INJ120 +37.68")
ok(abs(w14["INJ120"]["weighted_mean"] - 0.300028) < 1e-9, "S5 weighted 2014 INJ120 +30.00")
ok(abs(e24g["INJ010"] - 0.307138) < 1e-9, "S5 EU27 D_GE4 INJ010 30.71")
ok(abs(e24f["INJ120"] - 0.328261) < 1e-9, "S5 EU27 FAT INJ120 32.83")
ok(ls["D_GE4"]["top1_changed"] == ["H", "J", "S"], "S5 leading changed D_GE4 H,J,S")
ok(ls["FAT"]["tie_valid"] == ["A", "B", "M", "O"], "S5 leading FAT ties A,B,M,O")
ok(abs(expp["by_cat"]["INJ120"]["median"] - 0.466111) < 1e-9, "S5 excl DE IS IT INJ120 +46.61")

s5 = []
s5.append("# 补充表S5 敏感性分析汇总")
s5.append("")
s5.append("**Supplementary Table S5** Summary of sensitivity analyses")
s5.append("")
s5.append("> 数据源：阶段2 `results_stage2.json` 的 `sensitivity` 节与阶段3 `results_v02_addendum.json` 的 `paired_total_denominator` 节。主分析为主分母s12与UNK不超过20%主样本。配对差三个数值依次为INJ120、INJ050与INJ010的中位数，单位为百分点。")
s5.append("")
s5.append("| 编号 | 敏感性分析 | 主分析 | 敏感性结果 | 方向 |")
s5.append("|---|---|---|---|---|")
for code, title, main_txt, sens_txt, direction in rows5:
    s5.append(f"| {code} | {title} | {main_txt} | {sens_txt} | {direction} |")
s5.append("")
s5.append("注：CI为按国家整群bootstrap 95%百分位区间（2,000次，种子20261225）。D_GE4为缺勤超过3个日历日的非致死事故，FAT为致死事故。S7的D_GE4变化与FAT变化对应正文表4注的主趋势样本上报总数分母数值。S15剔除DE、IS、IT后配对样本为18对。")
s5.append("")
files["S5"] = OUT / "补充表S5_敏感性分析汇总.md"
files["S5"].write_text("\n".join(s5), encoding="utf-8")

# ----------------------------------------------------------------------------
# 补充表 S6
# ----------------------------------------------------------------------------
ind24 = D["industry_D_GE4"]["2024"]
ok(len(ind24) == 21, "S6 sectors 21")
s6 = []
s6.append("# 补充表S6 2024年行业层D_GE4全部12类中位份额")
s6.append("")
s6.append("**Supplementary Table S6** 2024 sector-level D_GE4 median share of all 12 injury types (21 NACE sections)")
s6.append("")
s6.append("> 数据源：阶段2 `results_stage2.json` 的 `industry_D_GE4.2024`。数值为各行业主样本国家（行业行未指明伤害类型份额不超过20%）中伤害类型份额的中位数，单位为百分比，主分母为12类已分类伤害合计（s12）。行业代码采用NACE一级大类。首位与次位类型及差距见正文表5 Panel A。")
s6.append("")
s6.append("| 行业代码 | 行业 | n | " + " | ".join(CATS) + " |")
s6.append("|---|---|---|" + "|".join(["---"] * 12) + "|")
for sec in sorted(ind24, key=lambda x: x):
    rec = ind24[sec]
    vals = [pct(rec["cats"][c]["median"]) for c in CATS]
    s6.append(f"| {sec} | {SEC[sec]} | {rec['n']} | " + " | ".join(vals) + " |")
s6.append("")
s6.append("注：n为该行业入主样本的国家数，范围为13至28国。行业行主筛选指该行业行自身的UNK份额不超过20%。")
s6.append("")
files["S6"] = OUT / "补充表S6_2024年行业层D_GE4全部12类中位份额.md"
files["S6"].write_text("\n".join(s6), encoding="utf-8")

# ----------------------------------------------------------------------------
# 补充表 S7
# ----------------------------------------------------------------------------
indf24 = D["industry_FAT"]["2024"]
ok(len(indf24) == 11, "S7 sectors 11")
s7 = []
s7.append("# 补充表S7 2024年行业层FAT全部12类中位份额与致死计数")
s7.append("")
s7.append("**Supplementary Table S7** 2024 sector-level FAT median share of all 12 injury types and fatal counts (11 NACE sections)")
s7.append("")
s7.append("> 数据源：阶段2 `results_stage2.json` 的 `industry_FAT.2024`。仅报告2024年至少10个主样本国家的11个行业（A、B、C、E、F、G、H、I、M、N、O）。数值为各行业主样本国家中伤害类型FAT份额的中位数（%），主分母为12类已分类伤害合计（s12）。致死计数中位为各行业贡献国家中致死事故数的中位数，少于10起与少于20起的国家数为计数小于阈值的国家个数。行业层致死计数较小，本表按描述性报告，不作正式比较或排序。")
s7.append("")
s7.append("| 行业代码 | 行业 | n | 致死计数中位 | 少于10起国家数 | 少于20起国家数 | " + " | ".join(CATS) + " |")
s7.append("|---|---|---|---|---|---|" + "|".join(["---"] * 12) + "|")
for sec in sorted(indf24, key=lambda x: x):
    rec = indf24[sec]
    vals = [pct(rec["cats"][c]["median"]) for c in CATS]
    s7.append(f"| {sec} | {SEC[sec]} | {rec['n']} | {rec['count_median']:.1f} | {rec['lt10']} | {rec['lt20']} | " + " | ".join(vals) + " |")
s7.append("")
s7.append("注：n为该行业入主样本的国家数，范围为10至20国。行业行主筛选指该行业行自身的UNK份额不超过20%。行业配对差见正文表5 Panel B与补充图S1。")
s7.append("")
files["S7"] = OUT / "补充表S7_2024年行业层FAT全部12类中位份额与致死计数.md"
files["S7"].write_text("\n".join(s7), encoding="utf-8")

# ----------------------------------------------------------------------------
# 补充表 S8（带日期分析计划）
# ----------------------------------------------------------------------------
plan_txt = (S2 / "分析计划.md").read_text(encoding="utf-8")
plan_lines = plan_txt.splitlines()
ok(plan_lines[0].startswith("# 阶段 2 · 分析计划"), "S8 plan title line")
s8_txt = "\n".join([
    "# 补充表S8 带日期分析计划（2026-12-25）",
    "",
    "**Supplementary Table S8** Dated analysis plan (December 25, 2026)",
    "",
    "> 来源：阶段2 `分析计划.md`（2026-12-25 定稿）全文。分析未公开注册。",
    "",
]) + "\n" + "\n".join(plan_lines[4:]) + "\n"
ok("2026-12-25" in s8_txt and "研究问题一" in s8_txt, "S8 plan contains date and questions")
files["S8"] = OUT / "补充表S8_带日期分析计划_2026-12-25.md"
files["S8"].write_text(s8_txt, encoding="utf-8")

# ----------------------------------------------------------------------------
# 补充图 S1 与 S2（拷贝 TIF + PNG，不改源文件）
# ----------------------------------------------------------------------------
fig_dir = S3 / "figures"
fig_map = [
    ("S1", "Figure5_sector_FAT_and_paired", "补充图S1_行业层FAT构成与行业配对差"),
    ("S2", "Figure1_sample_flow", "补充图S2_2014与2024年样本流与报告完整度"),
]
fig_files = {}
for code, src_stem, dst_stem in fig_map:
    for ext in (".tif", ".png"):
        src = fig_dir / (src_stem + ext)
        dst = OUT / (dst_stem + ext)
        ok(src.exists(), f"S{code} source figure exists {ext}")
        shutil.copyfile(src, dst)
        ok(sha256(src) == sha256(dst), f"S{code} figure hash copy matches {ext}")
        fig_files[f"{code}{ext}"] = {"source": str(src), "dest": str(dst),
                                     "bytes": dst.stat().st_size, "sha256": sha256(dst)}

cap_txt = """# 补充图注

**补充图S1 2024年行业层FAT构成与行业配对差。** Panel A为2024年至少10个主样本国家的11个行业FAT各类伤害类型中位份额与致死计数中位数。Panel B为同国同年FAT减D_GE4的INJ010（P4）与INJ120（P5）配对差及bootstrap 95%置信区间。源数据：figures/Figure5_source.csv。

**Supplementary Figure S1** Sector-level FAT composition and sector paired differences in 2024. Panel A shows median FAT shares of each injury type and median fatal counts for the 11 sections with at least 10 main-sample countries. Panel B shows within-country-year FAT minus D_GE4 paired differences for INJ010 (P4) and INJ120 (P5) with bootstrap 95% confidence intervals. Source data: Figure5_source.csv.

**补充图S2 2014与2024年样本流与报告完整度。** Panel A为D_GE4与FAT按年份的有效国家数与主样本国家数。Panel B为有效国家年未指明伤害类型（UNK）份额的中位数与最大值，水平线为20%主样本阈值。源数据：figures/Figure1_source.csv。

**Supplementary Figure S2** Sample flow and reporting completeness, 2014 and 2024. Panel A: number of valid and main-sample countries by year and severity for D_GE4 and FAT. Panel B: median and maximum unspecified (UNK) injury type share of the reported total among valid country-years by year and severity, with the horizontal line marking the 20% main-sample threshold. Source data: Figure1_source.csv.
"""
files["CAP"] = OUT / "补充图注.md"
files["CAP"].write_text(cap_txt, encoding="utf-8")

# ----------------------------------------------------------------------------
# 补充材料清单
# ----------------------------------------------------------------------------
index_lines = [
    "# 补充材料清单 · round-012 候选 1 中文投稿稿 v1（拟投《中国安全生产科学技术》）",
    "",
    "> 生成日期：2026-12-25 ｜ 对应正文稿：`Manuscript_zh_v1.md` 的补充材料列表 ｜ 生成脚本：`build_supplementary_zh_v1.py` ｜ 校验脚本：`verify_supplementary_zh_v1.py` ｜ 数据来源：阶段2 `results_stage2.json`、阶段2 `injury_industry_panel.csv`、阶段2 `分析计划.md`、阶段3 `results_v02_addendum.json`、阶段3 `results_supp_s4_unrestricted_total.json` 与 `figures/`。",
    "",
    "| 编号 | 文件 | 内容 | 数据来源 |",
    "|---|---|---|---|",
    "| 补充表S1 | `补充表S1_2024年国家主样本名单与排除情况.md` | 2024年D_GE4与FAT逐国上报总数、未指明计数与份额、有效与主样本判定、阈值与致死计数门槛、排除原因 | 阶段2面板2024年TOTAL行、`sample_flow` |",
    "| 补充表S2 | `补充表S2_2014年国家层面伤害类型构成中位份额与TOTAL分母对照.md` | 2014年国家主样本12类中位份额与四分位间距，s12与TOTAL双分母 | `results_v02_addendum.json` 的 `composition_by_denominator` |",
    "| 补充表S3 | `补充表S3_2024年国家间离散度与FAT国家层Wilson区间汇总.md` | 2024年D_GE4与FAT国家间离散度（中位、Q1–Q3、IQR、极值与国家）及FAT国家层Wilson 95%区间中位数 | `results_stage2.json` 的 `dispersion` 与 `wilson_2024_fat_summary` |",
    "| 补充表S4 | `补充表S4_无限定共同面板2014至2024年配对变化.md` | 无限定共同面板（D_GE4 27国，FAT 19国）2014至2024年配对变化，含s12与TOTAL双分母及主趋势样本TOTAL分母对照 | `change_2014_2024`、`results_supp_s4_unrestricted_total.json`、`results_v02_addendum.json` |",
    "| 补充表S5 | `补充表S5_敏感性分析汇总.md` | 15项敏感性分析汇总：替代分母、UNK阈值、FAT计数门槛、断序列旗标剔除、固定面板、留一法、行业筛选、两年合并、计数加权、EU27基准、首位规则与剔除DE、IS、IT | `results_stage2.json` 的 `sensitivity`、`results_v02_addendum.json` |",
    "| 补充表S6 | `补充表S6_2024年行业层D_GE4全部12类中位份额.md` | 2024年21个行业D_GE4的12类伤害类型中位份额与各行业国家数 | `industry_D_GE4.2024` |",
    "| 补充表S7 | `补充表S7_2024年行业层FAT全部12类中位份额与致死计数.md` | 2024年11个达标行业FAT的12类中位份额、致死计数中位与少于10起、少于20起国家数 | `industry_FAT.2024` |",
    "| 补充表S8 | `补充表S8_带日期分析计划_2026-12-25.md` | 2026-12-25带日期分析计划全文 | 阶段2 `分析计划.md` |",
    "| 补充图S1 | `补充图S1_行业层FAT构成与行业配对差.tif` 与同名 `.png` | 原英文稿Figure 5，2024年行业层FAT构成与行业配对差 | `figures/Figure5_sector_FAT_and_paired` |",
    "| 补充图S2 | `补充图S2_2014与2024年样本流与报告完整度.tif` 与同名 `.png` | 原英文稿Figure 1，2014与2024年样本流与报告完整度 | `figures/Figure1_sample_flow` |",
    "| 图注 | `补充图注.md` | 补充图S1与S2的中英文对照图注 | `figures/figure_captions.md` |",
    "",
    "说明：",
    "",
    "1. 补充表S1至S8均为Markdown源文件，供后续排版与转换为投稿系统提交格式使用。",
    "2. 补充图S1复制自`figures/Figure5_sector_FAT_and_paired`，补充图S2复制自`figures/Figure1_sample_flow`，源文件未改动，拷贝前后的SHA-256哈希一致。",
    "3. 补充表S4的TOTAL分母无限定共同面板结果由`build_supplementary_zh_v1.py`只读阶段2面板复算，并与阶段2 `change_2014_2024` 的s12结果逐类断言一致，输出落盘`results_supp_s4_unrestricted_total.json`。",
    "4. 未改动`Manuscript_zh_v1.md`、英文工作稿v0.3及更早版本、表1至表5、阶段1与阶段2原数据、图件源文件、文献、STROBE清单、公开仓库、投稿台账与投稿锁。",
    "",
]
files["INDEX"] = OUT / "补充材料清单.md"
files["INDEX"].write_text("\n".join(index_lines), encoding="utf-8")

# ----------------------------------------------------------------------------
# 汇总输出
# ----------------------------------------------------------------------------
out_summary = {}
for key, p in files.items():
    out_summary[key] = {"path": str(p.relative_to(S3)), "chars": len(p.read_text(encoding="utf-8")),
                        "bytes": p.stat().st_size, "sha256": sha256(p)}
out_summary.update({k: {"path": str(Path(v["dest"]).relative_to(S3)), "bytes": v["bytes"],
                        "sha256": v["sha256"], "source": str(Path(v["source"]).relative_to(S3))}
                    for k, v in fig_files.items()})

check_obj = {"n_checks": len(CHECKS), "violations": [c for c in CHECKS if not c[1]],
             "checks": CHECKS, "files": out_summary,
             "s4_total_json": {"path": S4_JSON.name, "bytes": S4_JSON.stat().st_size,
                               "sha256": sha256(S4_JSON)}}
(S3 / "build_supplementary_zh_v1_check.json").write_text(
    json.dumps(check_obj, ensure_ascii=False, indent=1), encoding="utf-8")
print("checks:", len(CHECKS), "violations:", len(check_obj["violations"]))
for key, p in files.items():
    print(key, p.name, len(p.read_text(encoding="utf-8")), "chars", p.stat().st_size, "bytes")
for k, v in fig_files.items():
    print(k, Path(v["dest"]).name, v["bytes"], "bytes", v["sha256"][:12])
