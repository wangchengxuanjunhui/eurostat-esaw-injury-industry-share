# -*- coding: utf-8 -*-
"""Create Figure 1-5 and source CSVs for round-012 candidate 1 from results_stage2.json."""
import csv
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S2 = os.path.join(BASE, "阶段2-Eurostat伤害类型行业")
FIG = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(S2, "results_stage2.json"), encoding="utf-8") as fh:
    R = json.load(fh)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8,
    "axes.titlesize": 9,
    "axes.labelsize": 8,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 7.5,
    "figure.dpi": 120,
})

CATS = ["INJ010", "INJ020", "INJ030", "INJ040", "INJ050", "INJ060",
        "INJ070", "INJ080", "INJ090", "INJ100", "INJ110", "INJ120"]
LABEL = {
    "INJ010": "Wounds/superficial", "INJ020": "Fractures", "INJ030": "Dislocations/sprains",
    "INJ040": "Amputations", "INJ050": "Concussion/internal", "INJ060": "Burns/frostbite",
    "INJ070": "Poisonings/infections", "INJ080": "Drowning/asphyxiation",
    "INJ090": "Sound/vibration/pressure", "INJ100": "Temperature/light/radiation",
    "INJ110": "Shocks/violence", "INJ120": "Multiple injuries",
}
SECTORS = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L",
           "M", "N", "O", "P", "Q", "R", "S", "T", "U"]
SECTOR_NAME = {
    "A": "A Agriculture", "B": "B Mining", "C": "C Manufacturing", "D": "D Electricity/gas",
    "E": "E Water/waste", "F": "F Construction", "G": "G Wholesale/retail",
    "H": "H Transport/storage", "I": "I Accommodation/food", "J": "J Information/comm.",
    "K": "K Finance/insurance", "L": "L Real estate", "M": "M Professional/technical",
    "N": "N Administrative", "O": "O Public administration", "P": "P Education",
    "Q": "Q Health/social", "R": "R Arts/recreation", "S": "S Other services",
    "T": "T Households", "U": "U Extraterritorial",
}
FAT_INDS = ["A", "B", "C", "E", "F", "G", "H", "I", "M", "N", "O"]
BLUE = "#2166ac"
ORANGE = "#d95f02"
GREY = "#777777"


def save(fig, name):
    fig.savefig(os.path.join(FIG, name + ".png"), dpi=300, bbox_inches="tight", facecolor="white")
    fig.savefig(os.path.join(FIG, name + ".tif"), dpi=600, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def write_csv(name, header, rows):
    with open(os.path.join(FIG, name), "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)


# ------------------------------------------------------------------ Figure 1
def figure1():
    keys = ["2014_D_GE4", "2014_FAT", "2024_D_GE4", "2024_FAT"]
    labels = ["2014\nD_GE4", "2014\nFAT", "2024\nD_GE4", "2024\nFAT"]
    bv = R["sample_flow"]["by_year_sev"]
    valid = [bv[k]["valid"] for k in keys]
    main = [bv[k]["main"] for k in keys]
    unk_med = [bv[k]["unk"]["median"] for k in keys]
    unk_max = [bv[k]["unk"]["max"] for k in keys]
    unk_geo = [bv[k]["unk"]["max_geo"] for k in keys]

    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.2))
    x = np.arange(4)
    w = 0.36
    ax = axes[0]
    ax.bar(x - w / 2, valid, w, color="#bdbdbd", label="Valid")
    ax.bar(x + w / 2, main, w, color=BLUE, label="Main (UNK ≤20%)")
    for i in range(4):
        ax.text(x[i] - w / 2, valid[i] + 0.4, str(valid[i]), ha="center", fontsize=7)
        ax.text(x[i] + w / 2, main[i] + 0.4, str(main[i]), ha="center", fontsize=7)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel("Countries")
    ax.set_ylim(0, 36)
    ax.set_title("A. Sample flow by year and severity")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2, frameon=False)
    ax.spines[["top", "right"]].set_visible(False)

    ax = axes[1]
    ax.bar(x, np.array(unk_med) * 100, 0.55, color=ORANGE, label="Median UNK share")
    ax.scatter(x, np.array(unk_max) * 100, color="black", zorder=3, s=16, label="Maximum")
    for i in range(4):
        ax.text(x[i], unk_med[i] * 100 + 2.0, f"{unk_med[i]*100:.2f}%", ha="center", fontsize=7)
        ax.text(x[i], unk_max[i] * 100 + 2.5, f"{unk_max[i]*100:.1f}% ({unk_geo[i]})",
                ha="center", fontsize=6.5)
    ax.axhline(20, color=GREY, linestyle="--", linewidth=1)
    ax.text(3.35, 20.8, "20% threshold", ha="right", fontsize=6.5, color=GREY)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel("UNK share of reported total (%)")
    ax.set_ylim(0, 118)
    ax.set_title("B. Unspecified injury type share (valid country-years)")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2, frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    save(fig, "Figure1_sample_flow")

    header = ["year_severity", "valid", "main", "thr10", "thr5", "fat_ge20", "fat_ge10",
              "unk_median", "unk_q1", "unk_q3", "unk_max", "unk_max_geo", "n_gt10", "n_gt20"]
    rows = []
    for k in keys:
        v = bv[k]
        u = v["unk"]
        rows.append([k, v["valid"], v["main"], v["thr10"], v["thr5"], v["fat_ge20"], v["fat_ge10"],
                     f"{u['median']:.6f}", f"{u['q1']:.6f}", f"{u['q3']:.6f}", f"{u['max']:.6f}",
                     u["max_geo"], u["n_gt10"], u["n_gt20"]])
    write_csv("Figure1_source.csv", header, rows)


# ------------------------------------------------------------------ Figure 2
def figure2():
    fig, axes = plt.subplots(2, 2, figsize=(8.6, 6.6))
    panels = [(axes[0, 0], "composition_2024", "D_GE4", "A. 2024 D_GE4 (n = 28)"),
              (axes[0, 1], "composition_2024", "FAT", "B. 2024 FAT (n = 20)"),
              (axes[1, 0], "composition_2014", "D_GE4", "C. 2014 D_GE4 (n = 28)"),
              (axes[1, 1], "composition_2014", "FAT", "D. 2014 FAT (n = 25)")]
    order = CATS[::-1]
    y = np.arange(len(order))
    for ax, key, sev, title in panels:
        cdict = R[key][sev]
        med = np.array([cdict[c]["median"] for c in order]) * 100
        q1 = np.array([cdict[c]["q1"] for c in order]) * 100
        q3 = np.array([cdict[c]["q3"] for c in order]) * 100
        color = BLUE if sev == "D_GE4" else ORANGE
        ax.barh(y, med, color=color, alpha=0.85)
        ax.errorbar(med, y, xerr=[med - q1, q3 - med], fmt="none", ecolor="black",
                    elinewidth=0.8, capsize=2)
        ax.set_yticks(y)
        ax.set_yticklabels([LABEL[c] for c in order], fontsize=6.8)
        ax.set_xlim(0, 70)
        ax.set_xlabel("Median share (%) with IQR")
        ax.set_title(title)
        ax.spines[["top", "right"]].set_visible(False)
        for i, c in enumerate(order):
            if med[i] >= 1.0:
                ax.text(q3[i] + 1.2, i, f"{med[i]:.1f}", va="center", fontsize=6.2)
    fig.tight_layout()
    save(fig, "Figure2_national_composition")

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
    write_csv("Figure2_source.csv", header, rows)


# ------------------------------------------------------------------ Figure 3
def figure3():
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 4.2), sharey=True)
    order = CATS[::-1]
    y = np.arange(len(order))
    for ax, yr in zip(axes, ["2024", "2014"]):
        cats = R["paired_fat_minus_ge4"][yr]
        med = np.array([cats[c]["median"] for c in order]) * 100
        lo = np.array([cats[c]["ci95"][0] for c in order]) * 100
        hi = np.array([cats[c]["ci95"][1] for c in order]) * 100
        colors = [BLUE if v >= 0 else ORANGE for v in med]
        ax.barh(y, med, color=colors, alpha=0.85)
        ax.errorbar(med, y, xerr=[med - lo, hi - med], fmt="none", ecolor="black",
                    elinewidth=0.8, capsize=2)
        ax.axvline(0, color="black", linewidth=0.8)
        ax.set_yticks(y)
        ax.set_yticklabels([LABEL[c] for c in order], fontsize=6.8)
        ax.set_xlim(-70, 75)
        ax.set_xlabel("FAT minus D_GE4 share (percentage points)")
        ax.set_title(f"{'A' if yr == '2024' else 'B'}. {yr} (n = {cats['INJ120']['n']} pairs)")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    save(fig, "Figure3_paired_difference")

    header = ["year", "injury_type", "n", "median", "q1", "q3", "ci_low", "ci_high",
              "n_pos", "n_neg", "n_zero"]
    rows = []
    for yr in ["2024", "2014"]:
        for c in CATS:
            x = R["paired_fat_minus_ge4"][yr][c]
            rows.append([yr, c, x["n"], f"{x['median']:.6f}", f"{x['q1']:.6f}", f"{x['q3']:.6f}",
                         f"{x['ci95'][0]:.6f}", f"{x['ci95'][1]:.6f}", x["n_pos"], x["n_neg"],
                         x["n_zero"]])
    write_csv("Figure3_source.csv", header, rows)


# ------------------------------------------------------------------ Figure 4
def figure4():
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 7.0), gridspec_kw={"width_ratios": [2.4, 1.2]})
    mat = np.array([[R["industry_D_GE4"]["2024"][s]["cats"][c]["median"] * 100 for c in CATS]
                    for s in SECTORS])
    ax = axes[0]
    im = ax.imshow(mat, aspect="auto", cmap="YlOrRd", vmin=0, vmax=50)
    ax.set_xticks(np.arange(len(CATS)))
    ax.set_xticklabels([LABEL[c] for c in CATS], rotation=50, ha="right", fontsize=6.8)
    ax.set_yticks(np.arange(len(SECTORS)))
    ax.set_yticklabels([SECTOR_NAME[s] for s in SECTORS], fontsize=6.8)
    for i in range(len(SECTORS)):
        for j in range(len(CATS)):
            v = mat[i, j]
            if v >= 1.0:
                ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=5.6,
                        color="white" if v > 32 else "black")
    ax.set_title("A. 2024 D_GE4 median injury type share (%) by section")
    cb = fig.colorbar(im, ax=ax, fraction=0.03, pad=0.02)
    cb.set_label("Median share (%)")

    ax = axes[1]
    top1 = [R["industry_D_GE4"]["2024"][s]["top1"] for s in SECTORS]
    gap = [R["industry_D_GE4"]["2024"][s]["top_gap"] * 100 for s in SECTORS]
    ypos = np.arange(len(SECTORS))[::-1]
    colors = [BLUE if t == "INJ010" else ORANGE for t in top1]
    ax.barh(ypos, gap, color=colors, alpha=0.85)
    ax.axvline(5, color=GREY, linestyle="--", linewidth=1)
    ax.text(5.3, len(SECTORS) - 0.6, "5 pp tie", fontsize=6.5, color=GREY)
    ax.set_yticks(ypos)
    ax.set_yticklabels([SECTOR_NAME[s].split()[0] for s in SECTORS], fontsize=6.8)
    ax.set_xlabel("Top-two gap (percentage points)")
    ax.set_title("B. Leading type gap")
    ax.set_xlim(0, max(gap) + 4)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    save(fig, "Figure4_sector_D_GE4")

    header = ["sector", "n"] + CATS + ["top1", "top2", "top_gap_pp", "tie_top_two"]
    rows = []
    for s in SECTORS:
        v = R["industry_D_GE4"]["2024"][s]
        rows.append([s, v["n"]] + [f"{v['cats'][c]['median']:.6f}" for c in CATS] +
                    [v["top1"], v["top2"], f"{v['top_gap']:.6f}", int(v["tie_top_two"])])
    write_csv("Figure4_source.csv", header, rows)


# ------------------------------------------------------------------ Figure 5
def figure5():
    fig, axes = plt.subplots(1, 2, figsize=(12.0, 4.8), gridspec_kw={"width_ratios": [1.7, 1.3]})
    mat = np.array([[R["industry_FAT"]["2024"][s]["cats"][c]["median"] * 100 for c in CATS]
                    for s in FAT_INDS])
    ax = axes[0]
    im = ax.imshow(mat, aspect="auto", cmap="YlOrRd", vmin=0, vmax=60)
    ax.set_xticks(np.arange(len(CATS)))
    ax.set_xticklabels([LABEL[c] for c in CATS], rotation=50, ha="right", fontsize=6.8)
    ax.set_yticks(np.arange(len(FAT_INDS)))
    ax.set_yticklabels([f"{SECTOR_NAME[s]} (n={R['industry_FAT']['2024'][s]['n']})"
                        for s in FAT_INDS], fontsize=6.8)
    for i in range(len(FAT_INDS)):
        for j in range(len(CATS)):
            v = mat[i, j]
            if v >= 1.0:
                ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=5.8,
                        color="white" if v > 40 else "black")
    ax.set_title("A. 2024 FAT median injury type share (%) by section")
    cb = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.02)
    cb.set_label("Median share (%)")

    ax = axes[1]
    ip = R["industry_paired_fat_minus_ge4_2024"]
    ypos = np.arange(len(FAT_INDS))[::-1]
    for i, s in enumerate(FAT_INDS):
        for c, color, offset, marker in [("INJ010", BLUE, 0.18, "o"), ("INJ120", ORANGE, -0.18, "s")]:
            x = ip[s][c]
            med = x["median"] * 100
            lo, hi = x["ci95"][0] * 100, x["ci95"][1] * 100
            ax.plot([lo, hi], [ypos[i] + offset, ypos[i] + offset], color=color, linewidth=1.2)
            ax.plot(med, ypos[i] + offset, marker=marker, color=color, markersize=4)
    ax.axvline(0, color="black", linewidth=0.8)
    ax.set_yticks(ypos)
    ax.set_yticklabels([SECTOR_NAME[s].split()[0] for s in FAT_INDS], fontsize=6.8)
    ax.set_xlabel("FAT minus D_GE4 (percentage points)")
    ax.set_title("B. Sector paired difference (median, 95% CI)")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(handles=[plt.Line2D([], [], color=BLUE, marker="o", label="INJ010 (P4)"),
                       plt.Line2D([], [], color=ORANGE, marker="s", label="INJ120 (P5)")],
              loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=2, frameon=False)
    fig.tight_layout()
    save(fig, "Figure5_sector_FAT_and_paired")

    header = ["sector", "n", "count_median", "lt10", "lt20"] + CATS + \
             ["INJ010_paired_median", "INJ010_ci_low", "INJ010_ci_high",
              "INJ120_paired_median", "INJ120_ci_low", "INJ120_ci_high"]
    rows = []
    for s in FAT_INDS:
        v = R["industry_FAT"]["2024"][s]
        a, b = ip[s]["INJ010"], ip[s]["INJ120"]
        rows.append([s, v["n"], v["count_median"], v["lt10"], v["lt20"]] +
                    [f"{v['cats'][c]['median']:.6f}" for c in CATS] +
                    [f"{a['median']:.6f}", f"{a['ci95'][0]:.6f}", f"{a['ci95'][1]:.6f}",
                     f"{b['median']:.6f}", f"{b['ci95'][0]:.6f}", f"{b['ci95'][1]:.6f}"])
    write_csv("Figure5_source.csv", header, rows)


if __name__ == "__main__":
    figure1()
    figure2()
    figure3()
    figure4()
    figure5()
    print("figures written to", FIG)
