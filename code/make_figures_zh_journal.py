# -*- coding: utf-8 -*-
"""按《中国安全生产科学技术》图表规范（通栏 16 cm 宽、图内文字 6 号=7.5 pt、彩色）
重绘 Manuscript_zh_v1.md 主图 图1~图3，数据完全取自阶段 2 results_stage2.json（不重算）。
输出：阶段3-Eurostat伤害类型行业/figures_zh_journal/{图1_国家构成,图2_配对差,图3_行业层}.png/.tif + source CSV
"""
import json, csv, sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat伤害类型行业")
S2 = ROOT.parent / "阶段2-Eurostat伤害类型行业"
OUT = ROOT / "figures_zh_journal"
OUT.mkdir(exist_ok=True)

with open(S2 / "results_stage2.json", encoding="utf-8") as fh:
    R = json.load(fh)

plt.rcParams.update({
    "font.family": "SimSun",
    "axes.unicode_minus": False,
    "font.size": 7.5,
    "axes.titlesize": 8,
    "axes.labelsize": 7.5,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 7.5,
    "figure.dpi": 150,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "mathtext.default": "regular",
})

CATS = ["INJ010", "INJ020", "INJ030", "INJ040", "INJ050", "INJ060",
        "INJ070", "INJ080", "INJ090", "INJ100", "INJ110", "INJ120"]
CN = {
    "INJ010": "伤口与浅表伤", "INJ020": "骨折", "INJ030": "脱位扭伤与劳损",
    "INJ040": "创伤性截肢", "INJ050": "脑震荡与内部损伤", "INJ060": "烧伤烫伤与冻伤",
    "INJ070": "中毒与感染", "INJ080": "溺水与窒息", "INJ090": "声音振动与压力",
    "INJ100": "温度光与辐射", "INJ110": "冲击与暴力", "INJ120": "多处损伤",
}
SECTORS = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L",
           "M", "N", "O", "P", "Q", "R", "S", "T", "U"]
SEC_CN = {
    "A": "A 农林渔业", "B": "B 采矿与采石", "C": "C 制造业", "D": "D 电力燃气",
    "E": "E 供水污水与废物", "F": "F 建筑业", "G": "G 批发零售与维修",
    "H": "H 运输与仓储", "I": "I 住宿与餐饮", "J": "J 信息与通信",
    "K": "K 金融与保险", "L": "L 房地产业", "M": "M 专业科学技术",
    "N": "N 行政与支持", "O": "O 公共管理与国防", "P": "P 教育",
    "Q": "Q 卫生与社会工作", "R": "R 艺术娱乐休闲", "S": "S 其他服务",
    "T": "T 住户活动", "U": "U 国际组织活动",
}
BLUE = "#2166ac"
ORANGE = "#d95f02"
GREY = "#777777"
W_IN = 16.0 / 2.54  # 通栏图宽 16.0 cm


def save(fig, stem):
    fig.savefig(OUT / (stem + ".png"), dpi=600, bbox_inches="tight", facecolor="white", pad_inches=0.02)
    fig.savefig(OUT / (stem + ".tif"), dpi=600, bbox_inches="tight", facecolor="white", pad_inches=0.02)
    plt.close(fig)


def write_csv(name, header, rows):
    with open(OUT / name, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh); w.writerow(header); w.writerows(rows)


def fig1():
    """图1 = 原 Figure 2 国家层面12类伤害类型构成（2024/2014 × D_GE4/FAT）。"""
    fig, axes = plt.subplots(2, 2, figsize=(W_IN, 4.05))
    panels = [(axes[0, 0], "composition_2024", "D_GE4", "A. 2024年 D_GE4（n=28）"),
              (axes[0, 1], "composition_2024", "FAT", "B. 2024年 FAT（n=20）"),
              (axes[1, 0], "composition_2014", "D_GE4", "C. 2014年 D_GE4（n=28）"),
              (axes[1, 1], "composition_2014", "FAT", "D. 2014年 FAT（n=25）")]
    order = CATS[::-1]
    y = np.arange(len(order))
    for k, (ax, key, sev, ttl) in enumerate(panels):
        cdict = R[key][sev]
        med = np.array([cdict[c]["median"] for c in order]) * 100
        q1 = np.array([cdict[c]["q1"] for c in order]) * 100
        q3 = np.array([cdict[c]["q3"] for c in order]) * 100
        color = BLUE if sev == "D_GE4" else ORANGE
        ax.barh(y, med, color=color, alpha=0.88, height=0.72)
        ax.errorbar(med, y, xerr=[np.maximum(med - q1, 0), np.maximum(q3 - med, 0)],
                    fmt="none", ecolor="black", elinewidth=0.6, capsize=1.6)
        ax.set_yticks(y)
        if k % 2 == 0:
            ax.set_yticklabels([CN[c] for c in order], fontsize=7.5)
        else:
            ax.set_yticklabels([])
            ax.tick_params(axis="y", length=0)
        ax.set_xlim(0, 70)
        ax.set_xticks([0, 20, 40, 60])
        ax.set_xlabel("中位份额（%）与四分位间距", labelpad=1.5)
        ax.set_title(ttl, loc="left", pad=3)
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(pad=1.5)
    fig.tight_layout(pad=0.25, w_pad=0.8, h_pad=0.5)
    save(fig, "图1_国家构成")

    header = ["year", "severity", "injury_type", "n", "median", "q1", "q3", "ci_low", "ci_high",
              "min", "min_geo", "max", "max_geo"]
    rows = []
    for yr, key in [("2024", "composition_2024"), ("2014", "composition_2014")]:
        for sev in ["D_GE4", "FAT"]:
            for c in CATS:
                x = R[key][sev][c]
                rows.append([yr, sev, c, x["n"], f"{x['median']:.6f}", f"{x['q1']:.6f}",
                             f"{x['q3']:.6f}", f"{x['ci95'][0]:.6f}", f"{x['ci95'][1]:.6f}",
                             f"{x['min']:.6f}", x["min_geo"], f"{x['max']:.6f}", x["max_geo"]])
    write_csv("图1_国家构成_source.csv", header, rows)


def fig2():
    """图2 = 原 Figure 3 同国同年 FAT 减 D_GE4 配对差（2024/2014）。"""
    fig, axes = plt.subplots(1, 2, figsize=(W_IN, 2.75), sharey=True)
    order = CATS[::-1]
    y = np.arange(len(order))
    for j, (ax, yr) in enumerate(zip(axes, ["2024", "2014"])):
        cats = R["paired_fat_minus_ge4"][yr]
        med = np.array([cats[c]["median"] for c in order]) * 100
        lo = np.array([cats[c]["ci95"][0] for c in order]) * 100
        hi = np.array([cats[c]["ci95"][1] for c in order]) * 100
        colors = [BLUE if v >= 0 else ORANGE for v in med]
        ax.barh(y, med, color=colors, alpha=0.88, height=0.72)
        ax.errorbar(med, y, xerr=[np.maximum(med - lo, 0), np.maximum(hi - med, 0)],
                    fmt="none", ecolor="black", elinewidth=0.6, capsize=1.6)
        ax.axvline(0, color="black", linewidth=0.6)
        ax.set_yticks(y)
        if j == 0:
            ax.set_yticklabels([CN[c] for c in order], fontsize=7.5)
        ax.tick_params(axis="y", length=0)
        ax.set_xlim(-70, 80)
        ax.set_xticks([-60, -30, 0, 30, 60])
        ax.set_xlabel("FAT 减 D_GE4 份额差（百分点）", labelpad=1.5)
        n = cats["INJ120"]["n"]
        ax.set_title(f"{'A' if yr == '2024' else 'B'}. {yr}年（n={n}对）", loc="left", pad=3)
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(pad=1.5)
    fig.tight_layout(pad=0.25, w_pad=0.6)
    save(fig, "图2_配对差")

    header = ["year", "injury_type", "n", "median", "q1", "q3", "ci_low", "ci_high",
              "n_pos", "n_neg", "n_zero"]
    rows = []
    for yr in ["2024", "2014"]:
        for c in CATS:
            x = R["paired_fat_minus_ge4"][yr][c]
            rows.append([yr, c, x["n"], f"{x['median']:.6f}", f"{x['q1']:.6f}", f"{x['q3']:.6f}",
                         f"{x['ci95'][0]:.6f}", f"{x['ci95'][1]:.6f}", x["n_pos"], x["n_neg"], x["n_zero"]])
    write_csv("图2_配对差_source.csv", header, rows)


def fig3():
    """图3 = 原 Figure 4 2024年行业层 D_GE4 构成（Panel A 热图 + Panel B 首位差距）。"""
    fig, axes = plt.subplots(1, 2, figsize=(W_IN, 4.55),
                             gridspec_kw={"width_ratios": [2.25, 1.25], "wspace": 0.28})
    mat = np.array([[R["industry_D_GE4"]["2024"][s]["cats"][c]["median"] * 100 for c in CATS]
                    for s in SECTORS])
    ax = axes[0]
    im = ax.imshow(mat, aspect="auto", cmap="YlOrRd", vmin=0, vmax=50, interpolation="nearest")
    ax.set_xticks(np.arange(len(CATS)))
    ax.set_xticklabels([CN[c] for c in CATS], rotation=50, ha="right", rotation_mode="anchor", fontsize=7.5)
    ax.set_yticks(np.arange(len(SECTORS)))
    ax.set_yticklabels([SEC_CN[s] for s in SECTORS], fontsize=7.5)
    ax.tick_params(length=0, pad=1.0)
    for i in range(len(SECTORS)):
        for j in range(len(CATS)):
            v = mat[i, j]
            if v >= 1.0:
                ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=7.5,
                        color="white" if v > 32 else "black")
    ax.set_title("A. 2024年 D_GE4 各行业12类伤害类型中位份额（%）", loc="left", pad=3)
    cb = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.015)
    cb.set_label("中位份额（%）", labelpad=2)
    cb.ax.tick_params(labelsize=7.5, width=0.6, length=2)

    ax = axes[1]
    top1 = [R["industry_D_GE4"]["2024"][s]["top1"] for s in SECTORS]
    gap = [R["industry_D_GE4"]["2024"][s]["top_gap"] * 100 for s in SECTORS]
    ypos = np.arange(len(SECTORS))
    colors = [BLUE if t == "INJ010" else ORANGE for t in top1]
    ax.barh(ypos, gap, color=colors, alpha=0.88, height=0.72)
    ax.axvline(5, color=GREY, linestyle="--", linewidth=0.8)
    ax.text(5.5, -1.35, "5 pp 并列线", fontsize=7.5, color=GREY, va="center")
    ax.set_yticks(ypos)
    ax.set_yticklabels(SECTORS, fontsize=7.5)
    ax.tick_params(axis="y", length=0, pad=1.5)
    ax.invert_yaxis()
    ax.set_ylim(len(SECTORS) - 0.4, -1.9)
    ax.set_xlabel("前两位中位份额差（百分点）", labelpad=1.5)
    ax.set_title("B. 各行业首位与次位伤害类型差距", loc="left", pad=3)
    ax.set_xlim(0, max(gap) + 6)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(handles=[plt.Line2D([], [], color=BLUE, linewidth=4, label="首位 INJ010"),
                       plt.Line2D([], [], color=ORANGE, linewidth=4, label="首位 INJ030")],
              loc="lower right", frameon=True, framealpha=0.92, edgecolor="none",
              handlelength=1.2, fontsize=7.5, borderaxespad=0.3)
    fig.tight_layout(pad=0.25)
    save(fig, "图3_行业层")

    header = ["sector", "n"] + CATS + ["top1", "top2", "top_gap_pp", "tie_top_two"]
    rows = []
    for s in SECTORS:
        v = R["industry_D_GE4"]["2024"][s]
        rows.append([s, v["n"]] + [f"{v['cats'][c]['median']:.6f}" for c in CATS] +
                    [v["top1"], v["top2"], f"{v['top_gap']:.6f}", int(v["tie_top_two"])])
    write_csv("图3_行业层_source.csv", header, rows)


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("written to", OUT)
