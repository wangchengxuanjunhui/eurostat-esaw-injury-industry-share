# -*- coding: utf-8 -*-
"""Verify figures, source CSVs and figure-source JSON for round-012 stage 3."""
import csv
import json
import os

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
S2 = os.path.join(BASE, "阶段2-Eurostat伤害类型行业")
FIG = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(S2, "results_stage2.json"), encoding="utf-8") as fh:
    R = json.load(fh)

checks = []


def check(cond, msg):
    checks.append({"ok": bool(cond), "msg": msg})
    if not cond:
        print("FAIL:", msg)


for base in ["Figure1_sample_flow", "Figure2_national_composition", "Figure3_paired_difference",
             "Figure4_sector_D_GE4", "Figure5_sector_FAT_and_paired"]:
    for ext in [".png", ".tif"]:
        p = os.path.join(FIG, base + ext)
        check(os.path.exists(p) and os.path.getsize(p) > 50000, f"{base}{ext} exists and >50KB")

for csv_name in ["Figure1_source.csv", "Figure2_source.csv", "Figure3_source.csv",
                 "Figure4_source.csv", "Figure5_source.csv"]:
    check(os.path.exists(os.path.join(FIG, csv_name)), f"{csv_name} exists")

# Figure1 source
rows = list(csv.DictReader(open(os.path.join(FIG, "Figure1_source.csv"), encoding="utf-8-sig")))
check(len(rows) == 4, "Figure1 source 4 rows")
bv = R["sample_flow"]["by_year_sev"]
for r in rows:
    check(int(r["valid"]) == bv[r["year_severity"]]["valid"], f"Figure1 valid {r['year_severity']}")
    check(int(r["main"]) == bv[r["year_severity"]]["main"], f"Figure1 main {r['year_severity']}")

# Figure2 source
rows = list(csv.DictReader(open(os.path.join(FIG, "Figure2_source.csv"), encoding="utf-8-sig")))
check(len(rows) == 48, "Figure2 source 48 rows (4 groups x 12 types)")
for r in rows:
    key = "composition_" + r["year"]
    x = R[key][r["severity"]][r["injury_type"]]
    check(abs(float(r["median"]) - x["median"]) < 1e-6, f"Figure2 median {r['year']} {r['severity']} {r['injury_type']}")

# Figure3 source
rows = list(csv.DictReader(open(os.path.join(FIG, "Figure3_source.csv"), encoding="utf-8-sig")))
check(len(rows) == 24, "Figure3 source 24 rows")
for r in rows:
    x = R["paired_fat_minus_ge4"][r["year"]][r["injury_type"]]
    check(abs(float(r["median"]) - x["median"]) < 1e-6, f"Figure3 median {r['year']} {r['injury_type']}")

# Figure4 source
rows = list(csv.DictReader(open(os.path.join(FIG, "Figure4_source.csv"), encoding="utf-8-sig")))
check(len(rows) == 21, "Figure4 source 21 rows")
for r in rows:
    v = R["industry_D_GE4"]["2024"][r["sector"]]
    check(int(r["n"]) == v["n"], f"Figure4 n {r['sector']}")
    check(abs(float(r["INJ010"]) - v["cats"]["INJ010"]["median"]) < 1e-6, f"Figure4 INJ010 {r['sector']}")

# Figure5 source
rows = list(csv.DictReader(open(os.path.join(FIG, "Figure5_source.csv"), encoding="utf-8-sig")))
check(len(rows) == 11, "Figure5 source 11 rows")
ip = R["industry_paired_fat_minus_ge4_2024"]
for r in rows:
    check(abs(float(r["INJ010_paired_median"]) - ip[r["sector"]]["INJ010"]["median"]) < 1e-6,
          f"Figure5 paired INJ010 {r['sector']}")
    check(abs(float(r["INJ120_paired_median"]) - ip[r["sector"]]["INJ120"]["median"]) < 1e-6,
          f"Figure5 paired INJ120 {r['sector']}")

n_checks = len(checks)
n_fail = sum(1 for c in checks if not c["ok"])
out = {"n_checks": n_checks, "failures": n_fail, "checks": checks}
with open(os.path.join(FIG, "verify_figures.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
print(f"checks={n_checks} failures={n_fail}")
raise SystemExit(1 if n_fail else 0)
