# -*- coding: utf-8 -*-
"""从 stage1_injury_industry_check.json 提取简报所需汇总（不联网）。"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
J = json.loads((HERE / "stage1_injury_industry_check.json").read_text(encoding="utf-8"))
inv = J["inventory_total_nace"]
tot = J["totals_sum12_denominator"]
sec = J["section_profiles"]
out = {}

# 1 country UNK shares 2024
for k in ("2024_D_GE4", "2024_FAT", "2014_D_GE4", "2014_FAT"):
    c = inv[k]["countries"]
    rows = sorted(c.items(), key=lambda kv: -(kv[1]["unk_over_total"] or 0))
    out["unk_" + k] = [(g, r["unk_over_total"], r["coverage_known_over_total"], r["total"]) for g, r in rows[:16]]

# 2 main sample category medians
for k in ("2024_D_GE4_main_unk20", "2024_FAT_main_unk20", "2014_D_GE4_main_unk20", "2014_FAT_main_unk20",
          "2024_D_GE4_all_valid", "2024_FAT_all_valid"):
    t = tot[k]
    out["cats_" + k] = {"n": t["n_countries"], "rows": [(r["cat"], r["median"], r["q1"], r["q3"]) for r in t["categories"]]}

# 3 section FAT all_valid vs main
for tag in ("all_valid", "main_unk20"):
    b = sec["2024_FAT_" + tag]
    out["sec_FAT_" + tag] = {n: {"n": v["n_countries"], "top": v["top"]["cat"], "top_med": v["top"]["median"],
                                "INJ120": v["INJ120"], "INJ050": v["INJ050"], "INJ010": v["INJ010"],
                                "cnt_med": v["total_count_median"], "lt10": v["n_total_lt10"], "lt20": v["n_total_lt20"]}
                            for n, v in b.items()}
for tag in ("all_valid", "main_unk20"):
    b = sec["2024_D_GE4_" + tag]
    out["sec_DGE4_" + tag] = {n: {"n": v["n_countries"], "top": v["top"]["cat"], "top_med": v["top"]["median"],
                                 "INJ010": v["INJ010"], "INJ030": v["INJ030"], "cnt_med": v["total_count_median"]}
                             for n, v in b.items()}

# 4 paired national 2024/2014
for y in ("2024", "2014"):
    out["paired_total_" + y] = {k: v for k, v in J["paired_fat_minus_ge4"]["total"][y + "_TOTAL"]["by_category"].items()}
    out["paired_total_n_" + y] = J["paired_fat_minus_ge4"]["total"][y + "_TOTAL"]["n_pairs"]
    out["paired_total_pairs_" + y] = J["paired_fat_minus_ge4"]["total"][y + "_TOTAL"]["pairs"]

# 5 change 2014->2024
for sev in ("D_GE4", "FAT"):
    out["change_" + sev] = {"n": J["change_2014_2024_total"][sev]["n_common"],
                            "countries": J["change_2014_2024_total"][sev]["countries"],
                            "by_cat": J["change_2014_2024_total"][sev]["by_category"]}

# 6 section paired diff 2024
out["sec_pair"] = {c: J["paired_fat_minus_ge4"]["section_by_category_2024"].get(c) for c in ("INJ010", "INJ120", "INJ050")}

# 7 inventory num countries at TOTAL level
for k in ("2024_D_GE4", "2024_FAT", "2014_D_GE4", "2014_FAT"):
    out["invnum_" + k] = {"n": inv[k]["n_countries_total_gt0"],
                          "zero_known": inv[k]["zero_known_countries"],
                          "unk_gt10": len(inv[k]["unk_over_10pct"]),
                          "thr": {t: v["n"] for t, v in inv[k]["thresholds"].items()}}

# 8 FAT total count distribution at TOTAL level among all-valid and main
c24f = inv["2024_FAT"]["countries"]
tot24 = {g: (tot["2024_FAT_all_valid"]["countries"]) for g in c24f}
out["fat2024_unk_sorted"] = sorted([(g, r["unk_over_total"], r["total"], r["coverage_known_over_total"]) for g, r in c24f.items()],
                                   key=lambda x: -(x[1] or 0))
out["dge4_2024_unk_sorted"] = sorted([(g, r["unk_over_total"], r["total"]) for g, r in inv["2024_D_GE4"]["countries"].items()],
                                     key=lambda x: -(x[1] or 0))

(HERE / "_summary.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for k in sorted(out):
    print("==", k)
    print(json.dumps(out[k], ensure_ascii=False)[:2400])
