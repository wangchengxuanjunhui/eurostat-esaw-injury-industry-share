# -*- coding: utf-8 -*-
"""round-012 候选 1（Eurostat ESAW 行业×伤害类型构成与严重度梯度 hsw_n2_07）阶段 1 数据核查。

只读取数（Eurostat API，缓存 _cache/hsw_n2_07_NR_2014_2024.json）：
unit=NR, severity=D_GE4 与 FAT, time=2014 与 2024，全部 nace_r2（TOTAL、A_C-N、21 个一级大类）
与全部 injury 类别（TOTAL、INJ010–INJ120 共 12 类、OTH、UNK）。
输出 stage1_injury_industry_check.json，不改任何稿件、台账或锁。
"""
import collections
import json
import statistics as st
import time as _time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache"
CACHE.mkdir(exist_ok=True)
OUT = HERE / "stage1_injury_industry_check.json"

DS = "hsw_n2_07"
YEARS = ["2014", "2024"]
SEVS = ["D_GE4", "FAT"]
INJ12 = ["INJ%03d" % i for i in range(10, 130, 10)]
CANDS = INJ12 + ["OTH", "UNK"]
GEO_OK = lambda g: len(g) == 2 and g.isalpha() and g not in ("EU", "ZK")


def fetch(ds, params, tag):
    fp = CACHE / (tag + ".json")
    if fp.exists():
        return json.loads(fp.read_text(encoding="utf-8"))
    q = {"format": "JSON", "lang": "EN"}
    q.update(params)
    url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/%s?%s" % (
        ds, urllib.parse.urlencode(q, doseq=True))
    last = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=240) as r:
                d = json.load(r)
            fp.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
            return d
        except Exception as e:  # noqa: BLE001
            last = e
            _time.sleep(3 * (attempt + 1))
    raise last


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
    recs = {}
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids}
        recs[(rec["severity"], rec["nace_r2"], rec["injury"], rec["geo"], rec["time"])] = float(v)
    status = {}
    for k, sflag in d.get("status", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids}
        status[(rec["severity"], rec["nace_r2"], rec["injury"], rec["geo"], rec["time"])] = sflag
    labs = {dim: d["dimension"][dim]["category"].get("label", {}) for dim in ids}
    return recs, status, labs


def r4(x):
    return None if x is None else round(float(x), 4)


def r2(x):
    return None if x is None else round(float(x), 2)


def med(vals):
    vals = [x for x in vals if x is not None]
    return r4(st.median(vals)) if vals else None


def q1q3(vals):
    vals = sorted(x for x in vals if x is not None)
    if len(vals) < 4:
        return None, None
    n = len(vals)
    lo = vals[: n // 2]
    hi = vals[(n + 1) // 2:]
    return r4(st.median(lo)), r4(st.median(hi))


def main():
    d = fetch(DS, {"unit": "NR", "severity": SEVS, "time": YEARS},
              "hsw_n2_07_NR_2014_2024")
    recs, status, labs = unpack(d)
    inj_labs = labs.get("injury", {})
    nace_labs = labs.get("nace_r2", {})
    geos = sorted(g for g in labs.get("geo", {}) if GEO_OK(g))
    naces = sorted(k for k in nace_labs if k not in ("TOTAL", "UNK"))
    sections = sorted(k for k in naces if len(k) == 1)

    out = {
        "dataset": DS,
        "label": d.get("label"),
        "updated": d.get("updated"),
        "dimensions": d.get("id"),
        "nace_labels": {k: nace_labs[k] for k in ["TOTAL", "A_C-N"] + naces},
        "injury_labels": {k: inj_labs[k] for k in ["TOTAL"] + CANDS},
        "geo_codes": geos,
        "status_flag_counts_all": dict(collections.Counter(status.values())),
        "note": "Read-only Eurostat API fetch, 2014 and 2024, unit NR, severity D_GE4 and FAT.",
    }

    # index[sev][year][nace][geo][inj] -> value
    idx = collections.defaultdict(lambda: collections.defaultdict(
        lambda: collections.defaultdict(lambda: collections.defaultdict(dict))))
    st_idx = collections.defaultdict(dict)
    for (sev, nc, inj, g, y), v in recs.items():
        if not GEO_OK(g):
            continue
        idx[sev][y][nc][g][inj] = v
    for (sev, nc, inj, g, y), f in status.items():
        if not GEO_OK(g):
            continue
        if f:
            st_idx[(sev, y, nc, g, inj)] = f

    # ---------- flags summary (country level only)
    flags = {}
    for y in YEARS:
        for sev in SEVS:
            cnt = collections.Counter()
            by_geo = collections.defaultdict(list)
            for (s2, y2, nc, g, inj), f in st_idx.items():
                if s2 != sev or y2 != y:
                    continue
                cnt[f] += 1
                if "b" in f:
                    by_geo[g].append((nc, inj))
            flags["%s_%s" % (y, sev)] = {
                "flag_counts": dict(cnt),
                "b_flag_country_years": len(by_geo),
                "b_geos": sorted(by_geo),
            }
    out["flags"] = flags

    # ---------- per year/severity inventory at TOTAL nace
    def cells(sev, y, nc):
        return idx[sev][y].get(nc, {})

    inv = {}
    for y in YEARS:
        for sev in SEVS:
            gy = cells(sev, y, "TOTAL")
            rows = {}
            for g, dd in gy.items():
                tot = dd.get("TOTAL")
                if tot is None or tot <= 0:
                    continue
                s12 = sum(dd.get(c, 0.0) for c in INJ12)
                oth = dd.get("OTH", 0.0)
                unk = dd.get("UNK", 0.0)
                known = s12 + oth
                rows[g] = {
                    "total": tot, "sum12": s12, "oth": oth, "unk": unk,
                    "known": known,
                    "coverage_known_over_total": known / tot if tot else None,
                    "unk_over_total": unk / tot if tot else None,
                    "unk_over_known_plus_unk": unk / (known + unk) if (known + unk) > 0 else None,
                    "sum12_over_total": s12 / tot if tot else None,
                }
            cov = [r["coverage_known_over_total"] for r in rows.values()]
            unkt = [r["unk_over_total"] for r in rows.values()]
            unkk = [r["unk_over_known_plus_unk"] for r in rows.values()]
            hi = sorted([(g, r["unk_over_total"]) for g, r in rows.items() if r["unk_over_total"] is not None],
                        key=lambda x: -x[1])
            zero_known = sorted(g for g, r in rows.items() if r["known"] == 0 and r["total"] > 0)
            out_thr = {}
            for thr in (0.05, 0.10, 0.20, 0.25, 0.50):
                keep = sorted(g for g, r in rows.items() if r["sum12"] > 0 and r["unk_over_total"] is not None
                              and r["unk_over_total"] <= thr)
                exc = sorted(set(rows) - set(keep))
                out_thr["unk_le_%d" % int(thr * 100)] = {"n": len(keep), "countries": keep, "excluded": exc}
            inv["%s_%s" % (y, sev)] = {
                "n_countries_total_gt0": len(rows),
                "coverage_known_over_total": {"median": med(cov), "q1": q1q3(cov)[0], "q3": q1q3(cov)[1],
                                              "min": r4(min(cov)) if cov else None,
                                              "max": r4(max(cov)) if cov else None},
                "unk_over_total": {"median": med(unkt), "q1": q1q3(unkt)[0], "q3": q1q3(unkt)[1],
                                   "max": r4(max(unkt)) if unkt else None,
                                   "max_geo": hi[0][0] if hi else None},
                "unk_over_known_plus_unk": {"median": med(unkk), "max": r4(max(unkk)) if unkk else None},
                "top_unk_countries": [{"geo": g, "unk_over_total": r4(v)} for g, v in hi[:8]],
                "unk_over_10pct": [{"geo": g, "unk_over_total": r4(v)} for g, v in hi if v > 0.10],
                "zero_known_countries": zero_known,
                "thresholds": out_thr,
                "countries": {g: {k: r4(v) for k, v in r.items()} for g, r in rows.items()},
            }
    out["inventory_total_nace"] = inv

    # ---------- share computation helper
    def share_map(sev, y, nc, unk_thr=0.20, denom="sum12"):
        """returns {geo: {cat: share}} for countries with sum12>0 and unk/TOTAL<=thr."""
        gy = cells(sev, y, nc)
        res = {}
        for g, dd in gy.items():
            tot = dd.get("TOTAL", 0.0)
            s12 = sum(dd.get(c, 0.0) for c in INJ12)
            oth = dd.get("OTH", 0.0)
            unk = dd.get("UNK", 0.0)
            if tot <= 0 or s12 <= 0:
                continue
            if unk_thr is not None and unk / tot > unk_thr:
                continue
            if denom == "sum12":
                den = s12
                cats = INJ12
            elif denom == "known":
                den = s12 + oth
                cats = INJ12 + ["OTH"]
            else:  # total
                den = tot
                cats = INJ12 + ["OTH", "UNK"]
            if den <= 0:
                continue
            res[g] = {c: dd.get(c, 0.0) / den for c in cats}
        return res

    def profile_stats(smap, cats):
        rows = []
        for c in cats:
            vals = [smap[g][c] for g in smap if c in smap[g]]
            if not vals:
                continue
            q1, q3 = q1q3(vals)
            rows.append({"cat": c, "n": len(vals), "median": med(vals), "q1": q1, "q3": q3})
        rows.sort(key=lambda r: -(r["median"] or 0))
        return rows

    # ---------- national totals 2024 & 2014, candidate main sample unk<=20%
    totals = {}
    for y in YEARS:
        for sev in SEVS:
            for tag, thr in (("main_unk20", 0.20), ("all_valid", None)):
                sm = share_map(sev, y, "TOTAL", unk_thr=thr, denom="sum12")
                totals["%s_%s_%s" % (y, sev, tag)] = {
                    "n_countries": len(sm),
                    "countries": sorted(sm),
                    "categories": profile_stats(sm, INJ12),
                }
    out["totals_sum12_denominator"] = totals

    # sensitivity denominators on main sample 2024/2014
    sens = {}
    for y in YEARS:
        for sev in SEVS:
            for denom in ("sum12", "known", "total"):
                sm = share_map(sev, y, "TOTAL", unk_thr=0.20, denom=denom)
                cats = INJ12 if denom == "sum12" else (INJ12 + ["OTH"] if denom == "known" else INJ12 + ["OTH", "UNK"])
                stats = profile_stats(sm, cats)
                sens["%s_%s_%s" % (y, sev, denom)] = {
                    "n_countries": len(sm),
                    "top3": stats[:3],
                    "cat_INJ010_INJ030_INJ050_INJ120": {
                        c: next((r["median"] for r in stats if r["cat"] == c), None)
                        for c in ("INJ010", "INJ030", "INJ050", "INJ120")},
                }
    out["denominator_sensitivity"] = sens

    # ---------- section-level profiles 2024 (main unk20) and all-valid
    sec = {}
    for y in YEARS:
        for sev in SEVS:
            for tag, thr in (("main_unk20", 0.20), ("all_valid", None)):
                blocks = {}
                for nc in sections:
                    sm = share_map(sev, y, nc, unk_thr=thr, denom="sum12")
                    if len(sm) < 10:
                        continue
                    stats = profile_stats(sm, INJ12)
                    gy = cells(sev, y, nc)
                    cnts = {g: gy[g].get("TOTAL", 0.0) for g in sm}
                    blocks[nc] = {
                        "n_countries": len(sm),
                        "top": stats[0],
                        "second": stats[1],
                        "INJ010": next((r["median"] for r in stats if r["cat"] == "INJ010"), None),
                        "INJ030": next((r["median"] for r in stats if r["cat"] == "INJ030"), None),
                        "INJ050": next((r["median"] for r in stats if r["cat"] == "INJ050"), None),
                        "INJ120": next((r["median"] for r in stats if r["cat"] == "INJ120"), None),
                        "total_count_median": med(cnts.values()),
                        "n_total_lt10": sum(1 for v in cnts.values() if v < 10),
                        "n_total_lt20": sum(1 for v in cnts.values() if v < 20),
                        "n_total_ge10": sum(1 for v in cnts.values() if v >= 10),
                        "n_total_ge20": sum(1 for v in cnts.values() if v >= 20),
                    }
                sec["%s_%s_%s" % (y, sev, tag)] = blocks
    out["section_profiles"] = sec

    # ---------- paired FAT - D_GE4 at TOTAL nace and by section (main unk20)
    def paired_diff(y, nc, cat, thr=0.20):
        g4 = share_map("D_GE4", y, nc, unk_thr=thr, denom="sum12")
        gf = share_map("FAT", y, nc, unk_thr=thr, denom="sum12")
        common = sorted(set(g4) & set(gf))
        diffs = [gf[g][cat] - g4[g][cat] for g in common]
        return common, diffs

    pard = {}
    for y in YEARS:
        common, _ = paired_diff(y, "TOTAL", "INJ010")
        block = {"n_pairs": len(common), "pairs": common, "by_category": {}}
        for c in INJ12:
            _, diffs = paired_diff(y, "TOTAL", c)
            block["by_category"][c] = {
                "median_pp": r2(100 * st.median(diffs)) if diffs else None,
                "n_positive": sum(1 for d in diffs if d > 0),
                "n_negative": sum(1 for d in diffs if d < 0),
                "min_pp": r2(100 * min(diffs)) if diffs else None,
                "max_pp": r2(100 * max(diffs)) if diffs else None,
            }
        pard["%s_TOTAL" % y] = block
    # industry paired diff for INJ010 in 2024
    ind_pair = []
    for nc in sections:
        common, diffs = paired_diff("2024", nc, "INJ010")
        if len(common) < 10:
            continue
        ind_pair.append({
            "nace": nc, "label": nace_labs.get(nc),
            "n_pairs": len(common),
            "median_pp_INJ010": r2(100 * st.median(diffs)),
            "n_positive_INJ010": sum(1 for d in diffs if d > 0),
        })
    ind_pair.sort(key=lambda r: -(r["median_pp_INJ010"] if r["median_pp_INJ010"] is not None else -999))
    out["paired_fat_minus_ge4"] = {"total": pard, "section_INJ010_2024": ind_pair}

    # also industry paired diff for INJ120 and INJ050 2024
    ind_pair_all = {}
    for cat in ("INJ010", "INJ120", "INJ050"):
        rows = []
        for nc in sections:
            common, diffs = paired_diff("2024", nc, cat)
            if len(common) < 10:
                continue
            rows.append({"nace": nc, "n_pairs": len(common),
                         "median_pp": r2(100 * st.median(diffs)),
                         "n_positive": sum(1 for d in diffs if d > 0)})
        rows.sort(key=lambda r: -(r["median_pp"] if r["median_pp"] is not None else -999))
        ind_pair_all[cat] = rows
    out["paired_fat_minus_ge4"]["section_by_category_2024"] = ind_pair_all

    # ---------- 2014 -> 2024 paired change at TOTAL and by section (main sample)
    chg = {}
    for sev in SEVS:
        s14 = share_map(sev, "2014", "TOTAL", unk_thr=0.20, denom="sum12")
        s24 = share_map(sev, "2024", "TOTAL", unk_thr=0.20, denom="sum12")
        common = sorted(set(s14) & set(s24))
        block = {"n_common": len(common), "countries": common, "by_category": {}}
        for c in INJ12:
            ds = [s24[g][c] - s14[g][c] for g in common]
            block["by_category"][c] = {
                "median_pp": r2(100 * st.median(ds)) if ds else None,
                "n_up": sum(1 for d in ds if d > 0),
                "n_down": sum(1 for d in ds if d < 0),
            }
        chg[sev] = block
    out["change_2014_2024_total"] = chg

    # industry-level paired change 2014->2024 for INJ010 & INJ120
    ind_chg = {}
    for cat in ("INJ010", "INJ030", "INJ050", "INJ120"):
        for sev in SEVS:
            rows = []
            s14 = share_map(sev, "2014", "TOTAL", unk_thr=0.20, denom="sum12")
            s24 = share_map(sev, "2024", "TOTAL", unk_thr=0.20, denom="sum12")
            for nc in sections:
                a = share_map(sev, "2014", nc, unk_thr=0.20, denom="sum12")
                b = share_map(sev, "2024", nc, unk_thr=0.20, denom="sum12")
                common = sorted(set(a) & set(b))
                if len(common) < 10:
                    continue
                ds = [b[g][cat] - a[g][cat] for g in common]
                rows.append({"nace": nc, "n_common": len(common),
                             "median_pp": r2(100 * st.median(ds)),
                             "n_up": sum(1 for d in ds if d > 0)})
            rows.sort(key=lambda r: -(r["median_pp"] if r["median_pp"] is not None else -999))
            ind_chg["%s_%s" % (cat, sev)] = rows
    out["change_2014_2024_section"] = ind_chg

    # ---------- country-level 2024 summaries for main sample (for brief)
    country_rows = {}
    for sev in SEVS:
        sm = share_map(sev, "2024", "TOTAL", unk_thr=0.20, denom="sum12")
        gy = cells(sev, "2024", "TOTAL")
        country_rows[sev] = {
            g: {"total": gy[g].get("TOTAL"), "INJ010": r4(sm[g]["INJ010"]), "INJ030": r4(sm[g]["INJ030"]),
                "INJ050": r4(sm[g]["INJ050"]), "INJ120": r4(sm[g]["INJ120"])}
            for g in sorted(sm)
        }
    out["country_rows_2024_main"] = country_rows

    # ---------- radar cross-checks (all-valid, sum12 denominator, as radar used)
    def radar_top(sev, y):
        sm = share_map(sev, y, "TOTAL", unk_thr=None, denom="sum12")
        stats = profile_stats(sm, INJ12)
        return len(sm), {r["cat"]: r for r in stats}

    checks = []

    def chk(name, got, exp, tol=0.02):
        ok = got is not None and abs(got - exp) <= tol
        checks.append({"name": name, "got": got, "expected": exp, "ok": ok})
        return ok

    n24g, top24g = radar_top("D_GE4", "2024")
    n24f, top24f = radar_top("FAT", "2024")
    checks.append({"name": "2024 D_GE4 n_countries", "got": n24g, "expected": 30, "ok": n24g == 30})
    checks.append({"name": "2024 FAT n_countries", "got": n24f, "expected": 28, "ok": n24f == 28})
    chk("2024 D_GE4 INJ010 median %", 100 * top24g["INJ010"]["median"], 41.81)
    chk("2024 D_GE4 INJ030 median %", 100 * top24g["INJ030"]["median"], 26.32)
    chk("2024 D_GE4 INJ020 median %", 100 * top24g["INJ020"]["median"], 18.07)
    chk("2024 D_GE4 INJ050 median %", 100 * top24g["INJ050"]["median"], 2.87)
    chk("2024 FAT INJ120 median %", 100 * top24f["INJ120"]["median"], 38.75)
    chk("2024 FAT INJ050 median %", 100 * top24f["INJ050"]["median"], 25.87)
    chk("2024 FAT INJ020 median %", 100 * top24f["INJ020"]["median"], 9.12)
    chk("2024 FAT INJ080 median %", 100 * top24f["INJ080"]["median"], 5.43)
    # completeness and unk from inventory
    inv24 = inv["2024_D_GE4"]
    chk("2024 D_GE4 completeness median", inv24["coverage_known_over_total"]["median"], 0.9887, 0.005)
    chk("2024 D_GE4 unk_over_total median %", 100 * inv24["unk_over_total"]["median"], 1.13, 0.05)
    chk("2024 D_GE4 unk_over_total max %", 100 * inv24["unk_over_total"]["max"], 95.21, 0.1)
    # industry numbers (all_valid, sum12)
    sec24g = sec["2024_D_GE4_all_valid"]
    chk("2024 D_GE4 C INJ010 median %", 100 * sec24g["C"]["INJ010"], 46.45)
    chk("2024 D_GE4 H INJ030 median %", 100 * sec24g["H"]["INJ030"], 33.01)
    chk("2024 D_GE4 O INJ030 median %", 100 * sec24g["O"]["INJ030"], 37.42)
    sec24f = sec["2024_FAT_all_valid"]
    chk("2024 FAT H INJ120 median %", 100 * sec24f["H"]["INJ120"], 52.08)
    chk("2024 FAT F INJ120 median %", 100 * sec24f["F"]["INJ120"], 39.17)
    chk("2024 FAT C INJ120 median %", 100 * sec24f["C"]["INJ120"], 33.33)
    # industry paired diff INJ010 extremes from radars all-valid? radar used all profiles (no unk filter)
    # recompute radar-style paired (all valid)
    def pair_r(sev_a, sev_b, y, nc, cat):
        a = share_map(sev_a, y, nc, unk_thr=None, denom="sum12")
        b = share_map(sev_b, y, nc, unk_thr=None, denom="sum12")
        common = sorted(set(a) & set(b))
        return len(common), 100 * st.median([b[g][cat] - a[g][cat] for g in common]) if common else None
    for nc, exp_med, exp_n, exp_pos in (("Q", -19.98, 10, 1), ("O", -21.51, 18, 1), ("P", -22.44, 11, 0),
                                        ("H", -27.89, 26, 0), ("I", -43.63, 15, 1), ("C", -41.29, 23, 0),
                                        ("G", -38.79, 22, 3)):
        n, m = pair_r("D_GE4", "FAT", "2024", nc, "INJ010")
        checks.append({"name": "ind paired INJ010 %s n" % nc, "got": n, "expected": exp_n, "ok": n == exp_n})
        chk("ind paired INJ010 %s median pp" % nc, m, exp_med, 0.05)
    out["checks"] = checks
    out["checks_failed"] = [c for c in checks if not c["ok"]]

    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    # console summary
    print("written", OUT, "size", OUT.stat().st_size)
    print("checks failed:", len(out["checks_failed"]), out["checks_failed"][:10])
    for k in ("2024_D_GE4_main_unk20", "2024_FAT_main_unk20", "2014_D_GE4_main_unk20", "2014_FAT_main_unk20"):
        t = totals[k]
        print(k, "n=", t["n_countries"], [(r["cat"], r["median"], r["q1"], r["q3"]) for r in t["categories"][:4]])
    for k in ("2024_D_GE4", "2024_FAT", "2014_D_GE4", "2014_FAT"):
        print("thr", k, inv[k]["thresholds"]["unk_le_20"]["n"], inv[k]["thresholds"]["unk_le_20"]["excluded"],
              "| 10%:", inv[k]["thresholds"]["unk_le_10"]["n"], "| 5%:", inv[k]["thresholds"]["unk_le_5"]["n"])
    for k in ("2024_FAT", "2024_D_GE4", "2014_FAT", "2014_D_GE4"):
        print("inventory", k, "n_total=", inv[k]["n_countries_total_gt0"],
              "covMed", inv[k]["coverage_known_over_total"]["median"],
              "unkMed", inv[k]["unk_over_total"]["median"],
              "unkMax", inv[k]["unk_over_total"]["max"],
              "zero_known", inv[k]["zero_known_countries"])
    print("nation paired 2024:", {c: (v["median_pp"], v["n_positive"]) for c, v in pard["2024_TOTAL"]["by_category"].items()})
    print("nation paired 2014:", {c: (v["median_pp"], v["n_positive"]) for c, v in pard["2014_TOTAL"]["by_category"].items()})
    print("change FAT:", {c: (v["median_pp"], v["n_up"]) for c, v in chg["FAT"]["by_category"].items()})
    print("change D_GE4:", {c: (v["median_pp"], v["n_up"]) for c, v in chg["D_GE4"]["by_category"].items()})
    print("sections D_GE4 2024 main:", {n: (b["n_countries"], b["top"]["cat"], b["top"]["median"]) for n, b in sec["2024_D_GE4_main_unk20"].items()})
    print("sections FAT 2024 main:", {n: (b["n_countries"], b["top"]["cat"], b["top"]["median"], b["total_count_median"], b["n_total_lt10"]) for n, b in sec["2024_FAT_main_unk20"].items()})
    print("ind pair INJ010 2024 main:", [(r["nace"], r["median_pp_INJ010"], r["n_pairs"], r["n_positive_INJ010"]) for r in ind_pair])
    print("flags 2024 D_GE4:", flags["2024_D_GE4"]["flag_counts"], "b geos:", flags["2024_D_GE4"]["b_geos"])
    print("flags 2024 FAT:", flags["2024_FAT"]["flag_counts"], "b geos:", flags["2024_FAT"]["b_geos"])
    print("flags 2014 D_GE4:", flags["2014_D_GE4"]["flag_counts"], "b geos:", flags["2014_D_GE4"]["b_geos"])
    print("flags 2014 FAT:", flags["2014_FAT"]["flag_counts"], "b geos:", flags["2014_FAT"]["b_geos"])


if __name__ == "__main__":
    main()
