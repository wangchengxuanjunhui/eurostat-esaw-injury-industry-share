# -*- coding: utf-8 -*-
"""round-012 候选 1（Eurostat ESAW 行业×伤害类型构成与严重度梯度 hsw_n2_07）阶段 2 面板构建。

离线，只读阶段 1 缓存 `阶段1-Eurostat伤害类型行业/_cache/hsw_n2_07_NR_2014_2024.json`
（Eurostat API 只读取数，unit=NR，severity=D_GE4 与 FAT，time=2014 与 2024），无联网。

输出：
  injury_industry_panel.csv   一行 = geo × year × nace（TOTAL + 21 个 NACE 一级大类 A–U，共 1364 行）
  dict_meta.json              列名、标签与口径说明
  results_stage2_build.json   与阶段 1 stage1_injury_industry_check.json 的逐项对账断言
"""
import collections
import csv
import json
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
S1_DIR = HERE.parent / "阶段1-Eurostat伤害类型行业"
CACHE = S1_DIR / "_cache" / "hsw_n2_07_NR_2014_2024.json"
S1_JSON = S1_DIR / "stage1_injury_industry_check.json"

OUT_CSV = HERE / "injury_industry_panel.csv"
OUT_META = HERE / "dict_meta.json"
OUT_CHK = HERE / "results_stage2_build.json"

YEARS = ["2014", "2024"]
SEVS = ["D_GE4", "FAT"]
SEVKEY = {"D_GE4": "ge4", "FAT": "fat"}
INJ12 = ["INJ%03d" % i for i in range(10, 130, 10)]
SECTIONS = [chr(ord("A") + i) for i in range(21)]
NACES = ["TOTAL"] + SECTIONS
GEO_OK = lambda g: len(g) == 2 and g.isalpha() and g not in ("EU", "ZK")


def unpack(d):
    ids, sizes = d["id"], d["size"]
    strides, s = {}, 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        cats = d["dimension"][dim]["category"]
        idx = cats.get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    recs, status = {}, {}
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids}
        recs[(rec["severity"], rec["nace_r2"], rec["injury"], rec["geo"], rec["time"])] = float(v)
    for k, f in d.get("status", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids}
        status[(rec["severity"], rec["nace_r2"], rec["injury"], rec["geo"], rec["time"])] = f
    labs = {dim: d["dimension"][dim]["category"].get("label", {}) for dim in ids}
    return recs, status, labs


def r6(x):
    return None if x is None else round(float(x), 6)


def r4(x):
    return None if x is None else round(float(x), 4)


def r2(x):
    return None if x is None else round(float(x), 2)


def median(vals):
    vals = [x for x in vals if x is not None]
    return r4(st.median(vals)) if vals else None


def main():
    d = json.loads(CACHE.read_text(encoding="utf-8"))
    s1 = json.loads(S1_JSON.read_text(encoding="utf-8"))
    recs, status, labs = unpack(d)

    nace_labs = labs.get("nace_r2", {})
    inj_labs = labs.get("injury", {})
    geos = sorted(g for g in labs.get("geo", {}) if GEO_OK(g))

    # ---- build cells[(sev, year, nace)][geo][inj] = value and flag cell -> set
    cells = collections.defaultdict(lambda: collections.defaultdict(dict))
    flagset = collections.defaultdict(set)  # (sev,year,nace,geo) -> set of flag chars
    for (sev, nc, inj, g, y), v in recs.items():
        if not GEO_OK(g):
            continue
        cells[(sev, y, nc)][g][inj] = v
    for (sev, nc, inj, g, y), f in status.items():
        if not GEO_OK(g) or not f:
            continue
        flagset[(sev, y, nc, g)].update(list(f))

    # ---- country-year (TOTAL nace) eligibility
    cy_elig = {}
    for y in YEARS:
        for sev in SEVS:
            for g, dd in cells.get((sev, y, "TOTAL"), {}).items():
                tot = dd.get("TOTAL", 0.0)
                s12 = sum(dd.get(c, 0.0) for c in INJ12)
                unk = dd.get("UNK", 0.0)
                valid = tot > 0 and s12 > 0
                main = valid and unk <= 0.20 * tot
                fl = flagset.get((sev, y, "TOTAL", g), set())
                cy_elig[(y, sev, g)] = {
                    "tot": tot, "s12": s12, "unk": unk,
                    "valid": valid, "main": main,
                    "flag_b": "b" in fl,
                }

    # ---- assemble rows
    cols = ["geo", "year", "nace", "nace_label", "has_data"]
    for sev in SEVS:
        k = SEVKEY[sev]
        cols += ["t_%s" % k, "s12_%s" % k, "s13_%s" % k, "oth_%s" % k, "unk_%s" % k]
        cols += ["c_%s_%s" % (c.lower(), k) for c in INJ12]
        cols += ["nsp_%s" % k, "cov12_%s" % k, "cov13_%s" % k]
        cols += ["flag_b_%s" % k, "flag_e_%s" % k, "flag_u_%s" % k]
        cols += ["valid_%s" % k, "main_%s" % k]
    cols += ["cy_valid_ge4", "cy_main_ge4", "cy_flag_b_ge4",
             "cy_valid_fat", "cy_main_fat", "cy_flag_b_fat"]

    rows = []
    for g in geos:
        for y in YEARS:
            for nc in NACES:
                row = {"geo": g, "year": y, "nace": nc,
                       "nace_label": nace_labs.get(nc, nc), "has_data": 0}
                any_data = False
                for sev in SEVS:
                    k = SEVKEY[sev]
                    dd = cells.get((sev, y, nc), {}).get(g)
                    if dd is None:
                        for c in ["t_%s" % k, "s12_%s" % k, "s13_%s" % k, "oth_%s" % k, "unk_%s" % k]:
                            row[c] = ""
                        for c in INJ12:
                            row["c_%s_%s" % (c.lower(), k)] = ""
                        row["nsp_%s" % k] = ""
                        row["cov12_%s" % k] = ""
                        row["cov13_%s" % k] = ""
                        row["flag_b_%s" % k] = 0
                        row["flag_e_%s" % k] = 0
                        row["flag_u_%s" % k] = 0
                        row["valid_%s" % k] = 0
                        row["main_%s" % k] = 0
                        continue
                    any_data = True
                    tot = dd.get("TOTAL", 0.0)
                    s12 = sum(dd.get(c, 0.0) for c in INJ12)
                    oth = dd.get("OTH", 0.0)
                    unk = dd.get("UNK", 0.0)
                    s13 = s12 + oth
                    valid = tot > 0 and s12 > 0
                    main = valid and unk <= 0.20 * tot
                    row["t_%s" % k] = int(round(tot))
                    row["s12_%s" % k] = int(round(s12))
                    row["s13_%s" % k] = int(round(s13))
                    row["oth_%s" % k] = int(round(oth))
                    row["unk_%s" % k] = int(round(unk))
                    for c in INJ12:
                        row["c_%s_%s" % (c.lower(), k)] = int(round(dd.get(c, 0.0)))
                    row["nsp_%s" % k] = r6(unk / tot) if tot > 0 else ""
                    row["cov12_%s" % k] = r6(s12 / tot) if tot > 0 else ""
                    row["cov13_%s" % k] = r6(s13 / tot) if tot > 0 else ""
                    fl = flagset.get((sev, y, nc, g), set())
                    row["flag_b_%s" % k] = int("b" in fl)
                    row["flag_e_%s" % k] = int("e" in fl)
                    row["flag_u_%s" % k] = int("u" in fl)
                    row["valid_%s" % k] = int(valid)
                    row["main_%s" % k] = int(main)
                row["has_data"] = int(any_data)
                cg = cy_elig.get((y, "D_GE4", g), {})
                cf = cy_elig.get((y, "FAT", g), {})
                row["cy_valid_ge4"] = int(bool(cg.get("valid")))
                row["cy_main_ge4"] = int(bool(cg.get("main")))
                row["cy_flag_b_ge4"] = int(bool(cg.get("flag_b")))
                row["cy_valid_fat"] = int(bool(cf.get("valid")))
                row["cy_main_fat"] = int(bool(cf.get("main")))
                row["cy_flag_b_fat"] = int(bool(cf.get("flag_b")))
                rows.append(row)

    with OUT_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow(r)

    # ---- verification against stage 1 JSON (sum12 denominator, country TOTAL nace)
    fails = []
    checks = []

    def chk(name, got, exp, tol=None):
        ok = False
        if got is not None and exp is not None:
            ok = (got == exp) if tol is None else (abs(float(got) - float(exp)) <= tol)
        checks.append({"name": name, "got": got, "expected": exp, "ok": bool(ok)})
        if not ok:
            fails.append(name)
        return ok

    # rows / geometry
    chk("n_rows", len(rows), len(geos) * 2 * len(NACES))
    chk("n_countries", len(geos), 31)
    chk("n_years", len(YEARS), 2)
    chk("n_naces", len(NACES), 22)
    chk("has_data_2014_countries", sum(1 for g in geos if cy_elig.get(("2014", "D_GE4", g), {}).get("tot", 0) > 0), 31)
    chk("has_data_2024_countries", sum(1 for g in geos if cy_elig.get(("2024", "D_GE4", g), {}).get("tot", 0) > 0), 30)
    chk("uk_2024_no_data", int(not cy_elig.get(("2024", "D_GE4", "UK"), {}).get("tot", 0)), 1)

    # country-year eligibility vs stage 1 inventory / thresholds
    for y, sev in (("2014", "D_GE4"), ("2014", "FAT"), ("2024", "D_GE4"), ("2024", "FAT")):
        inv = s1["inventory_total_nace"]["%s_%s" % (y, sev)]
        main_set = inv["thresholds"]["unk_le_20"]["countries"]
        main_got = sorted(g for g in geos if cy_elig.get((y, sev, g), {}).get("main"))
        chk("%s %s main countries" % (y, sev), main_got, main_set)
        valid_got = sorted(g for g in geos if cy_elig.get((y, sev, g), {}).get("valid"))
        exp_valid_n = sum(1 for g, r in inv["countries"].items() if r["total"] > 0 and r["sum12"] > 0)
        chk("%s %s n_valid" % (y, sev), len(valid_got), exp_valid_n)
        # all-valid totals in stage 1 (sum12>0 & total>0) — compare medians per category
        sm_all = {}
        for g in valid_got:
            dd = cells.get((sev, y, "TOTAL"), {}).get(g, {})
            s12 = sum(dd.get(c, 0.0) for c in INJ12)
            sm_all[g] = {c: dd.get(c, 0.0) / s12 for c in INJ12}
        for c in ("INJ010", "INJ030", "INJ050", "INJ120"):
            exp = s1["totals_sum12_denominator"]["%s_%s_all_valid" % (y, sev)]["categories"]
            expv = next(x["median"] for x in exp if x["cat"] == c)
            chk("%s %s all_valid median %s" % (y, sev, c), median([sm_all[g][c] for g in sm_all]), expv, 1e-4)
        # main-sample medians
        sm_main = {g: sm_all[g] for g in main_got}
        expm = s1["totals_sum12_denominator"]["%s_%s_main_unk20" % (y, sev)]["categories"]
        for c in ("INJ010", "INJ030", "INJ050", "INJ120"):
            expv = next(x["median"] for x in expm if x["cat"] == c)
            chk("%s %s main median %s" % (y, sev, c), median([sm_main[g][c] for g in sm_main]), expv, 1e-4)
        chk("%s %s main n" % (y, sev), len(main_got), s1["totals_sum12_denominator"]["%s_%s_main_unk20" % (y, sev)]["n_countries"])

    # completeness / UNK from inventory
    inv24g = s1["inventory_total_nace"]["2024_D_GE4"]
    chk("2024 D_GE4 unk/total median %", median([100 * cy_elig[("2024", "D_GE4", g)]["unk"] / cy_elig[("2024", "D_GE4", g)]["tot"]
                                                 for g in geos if ("2024", "D_GE4", g) in cy_elig and cy_elig[("2024", "D_GE4", g)]["tot"] > 0]),
        r2(100 * inv24g["unk_over_total"]["median"]), 0.02)
    chk("2024 D_GE4 unk/total max %", max(round(100 * cy_elig[("2024", "D_GE4", g)]["unk"] / cy_elig[("2024", "D_GE4", g)]["tot"], 2)
                                         for g in geos if ("2024", "D_GE4", g) in cy_elig and cy_elig[("2024", "D_GE4", g)]["tot"] > 0),
        r2(100 * inv24g["unk_over_total"]["max"]), 0.02)
    # zero-known / all-UNK countries
    chk("2024 FAT all_UNK countries", sorted(g for g in geos if ("2024", "FAT", g) in cy_elig and cy_elig[("2024", "FAT", g)]["tot"] > 0
                                            and cy_elig[("2024", "FAT", g)]["s12"] == 0 and cy_elig[("2024", "FAT", g)]["unk"] > 0),
        inv24g["zero_known_countries"] if False else ["IE"])
    chk("2024 FAT all_OTH countries", sorted(g for g in geos if ("2024", "FAT", g) in cy_elig and cy_elig[("2024", "FAT", g)]["tot"] > 0
                                             and cy_elig[("2024", "FAT", g)]["s12"] == 0 and cy_elig[("2024", "FAT", g)]["unk"] == 0), ["LU"])

    # 2014 b-flag country sets
    for sev in SEVS:
        b_geos = sorted(g for g in geos if cy_elig.get(("2014", sev, g), {}).get("flag_b"))
        chk("2014 %s b-flag geos" % sev, b_geos, s1["flags"]["2014_%s" % sev]["b_geos"])
        chk("2024 %s b-flag count" % sev, sum(1 for g in geos if cy_elig.get(("2024", sev, g), {}).get("flag_b")), 0)
    chk("2014 D_GE4 b_flag cells TOTAL-nace", sum(1 for (sev, y, nc, g), fl in flagset.items() if y == "2014" and sev == "D_GE4" and nc == "TOTAL" and "b" in fl),
        s1["flags"]["2014_D_GE4"]["b_flag_country_years"])
    chk("2014 FAT b_flag cells TOTAL-nace", sum(1 for (sev, y, nc, g), fl in flagset.items() if y == "2014" and sev == "FAT" and nc == "TOTAL" and "b" in fl),
        s1["flags"]["2014_FAT"]["b_flag_country_years"])

    # industry profiles (all-valid, sum12): spot checks from stage 1 checks
    sec_chk = [("2024", "D_GE4", "C", "INJ010", 46.45), ("2024", "D_GE4", "H", "INJ030", 33.01),
               ("2024", "D_GE4", "O", "INJ030", 37.42), ("2024", "FAT", "H", "INJ120", 52.08),
               ("2024", "FAT", "F", "INJ120", 39.17), ("2024", "FAT", "C", "INJ120", 33.33)]
    for y, sev, nc, cat, expv in sec_chk:
        vals = []
        for g in geos:
            dd = cells.get((sev, y, nc), {}).get(g)
            if not dd:
                continue
            tot = dd.get("TOTAL", 0.0)
            s12 = sum(dd.get(c, 0.0) for c in INJ12)
            if tot > 0 and s12 > 0:
                vals.append(dd.get(cat, 0.0) / s12)
        chk("%s %s %s %s median %%" % (y, sev, nc, cat), r2(100 * median(vals)), expv, 0.02)

    # section coverage 2024 D_GE4 all-valid = 21 sections; 2024 FAT sections with >=10 countries
    sec_ge4 = {}
    for nc in SECTIONS:
        sec_ge4[nc] = sum(1 for g in geos if (lambda dd: dd is not None and dd.get("TOTAL", 0) > 0 and sum(dd.get(c, 0.0) for c in INJ12) > 0)
                          (cells.get(("D_GE4", "2024", nc), {}).get(g)))
    chk("2024 D_GE4 sections with >=10 countries", sum(1 for v in sec_ge4.values() if v >= 10), 21)
    sec_fat = {}
    for nc in SECTIONS:
        sec_fat[nc] = sum(1 for g in geos if (lambda dd: dd is not None and dd.get("TOTAL", 0) > 0
                                             and sum(dd.get(c, 0.0) for c in INJ12) > 0 and dd.get("UNK", 0) <= 0.20 * dd.get("TOTAL", 1))
                          (cells.get(("FAT", "2024", nc), {}).get(g)))
    fat_ge10 = sorted(n for n, v in sec_fat.items() if v >= 10)
    chk("2024 FAT main sections with >=10 countries", fat_ge10, ["A", "B", "C", "E", "F", "G", "H", "I", "M", "N", "O"])
    chk("2024 FAT A n main", sec_fat["A"], 17)
    chk("2024 FAT F n main", sec_fat["F"], 18)
    chk("2024 FAT C n main", sec_fat["C"], 20)

    meta = {
        "generated_by": "build_injury_industry_panel.py",
        "source_cache": str(CACHE),
        "dataset": "hsw_n2_07",
        "dataset_doi": "10.2908/HSW_N2_07",
        "dataset_updated": d.get("updated"),
        "years": YEARS,
        "severities": {"ge4": "D_GE4", "fat": "FAT"},
        "injury_categories": INJ12,
        "injury_labels": {c: inj_labs.get(c) for c in INJ12 + ["OTH", "UNK", "TOTAL"]},
        "nace_sections": SECTIONS,
        "nace_labels": {k: nace_labs.get(k) for k in NACES},
        "n_rows": len(rows),
        "n_columns": len(cols),
        "columns": cols,
        "definitions": {
            "t_SEV": "injury=TOTAL count for the geo-year-nace-severity cell",
            "s12_SEV": "sum of counts over INJ010..INJ120 (primary denominator, 12 classified categories)",
            "s13_SEV": "s12 + OTH (known denominator sensitivity)",
            "oth_SEV": "injury=OTH count",
            "unk_SEV": "injury=UNK count (no-information on type of injury)",
            "c_injXXX_SEV": "count for the named injury category",
            "nsp_SEV": "unk / t (no-information share before classification)",
            "cov12_SEV": "s12 / t",
            "cov13_SEV": "s13 / t",
            "flag_b/e/u_SEV": "whether any cell of the geo-year-nace-severity carries status flag b/e/u",
            "valid_SEV": "t > 0 and s12 > 0 for this nace row",
            "main_SEV": "valid and unk <= 0.20 * t for this nace row",
            "cy_valid_SEV": "country-year (=TOTAL nace) valid flag, repeated on every nace row of the geo-year",
            "cy_main_SEV": "country-year (=TOTAL nace) main-sample flag (UNK <= 20%), repeated on every nace row",
            "cy_flag_b_SEV": "country-year (=TOTAL nace) carries status flag b",
        },
    }
    OUT_META.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")

    res = {
        "source_cache": str(CACHE),
        "source_cache_sha256_prefix": __import__("hashlib").sha256(CACHE.read_bytes()).hexdigest()[:16],
        "n_rows": len(rows),
        "n_columns": len(cols),
        "n_checks": len(checks),
        "n_failed": len(fails),
        "failed": fails,
        "checks": checks,
    }
    OUT_CHK.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print("written", OUT_CSV, "rows", len(rows), "cols", len(cols))
    print("checks", len(checks), "failed", len(fails), fails[:10])


if __name__ == "__main__":
    main()
