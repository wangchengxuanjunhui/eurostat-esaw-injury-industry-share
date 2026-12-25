# -*- coding: utf-8 -*-
"""round-012 候选 1（Eurostat ESAW 行业×伤害类型构成与严重度梯度 hsw_n2_07）阶段 2 主分析。

离线只读 `injury_industry_panel.csv`（1364 行 × 61 列）与阶段 1 缓存（仅取 EU27_2020 汇总行），
按 `分析计划.md` 计算：
  表 1 样本流与报告完整度（含图 1 源数据）
  表 2 国家层面 2024 与 2014 年 12 类伤害构成（图 2 源数据）
  表 3 同国同年 FAT 减 D_GE4 配对差（2024 与 2014，图 3 源数据，含 FAT 计数门槛子集）
  表 4 2014 至 2024 全国层同国配对变化
  表 5 行业层 D_GE4 构成谱（21 个行业，图 4 源数据）
  表 6 行业层 FAT 构成谱与行业配对差（11 个达标行业，P4 与 P5，图 5 源数据）
  表 7 国家间离散度与 UNK 分布（含 2024 FAT 国家层 Wilson 区间）
  表 8 敏感性分析汇总（12 项）

输出：results_stage2.json、结果.md
随机种子 20261225，国家整群 bootstrap B=2000，符号翻转置换 20000 次。
不改稿件、阶段 1 数据、台账或投稿锁，不联网。
"""
import csv
import json
import random
import statistics as st
from collections import defaultdict
from math import comb, erf, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
PANEL = HERE / "injury_industry_panel.csv"
OUT_JSON = HERE / "results_stage2.json"
OUT_MD = HERE / "结果.md"
CACHE = HERE.parent / "阶段1-Eurostat伤害类型行业" / "_cache" / "hsw_n2_07_NR_2014_2024.json"

SEED = 20261225
B = 2000
BP = 20000

CATS = ["INJ010", "INJ020", "INJ030", "INJ040", "INJ050", "INJ060",
        "INJ070", "INJ080", "INJ090", "INJ100", "INJ110", "INJ120"]
SEVS = ["D_GE4", "FAT"]
TAG = {"D_GE4": "ge4", "FAT": "fat"}
SHORT = {c: "s" + c[3:] for c in CATS}
CN = {
    "INJ010": "伤口与浅表损伤", "INJ020": "骨折", "INJ030": "脱位扭伤拉伤",
    "INJ040": "创伤性截肢", "INJ050": "脑震荡与内部损伤", "INJ060": "烧伤烫伤与冻伤",
    "INJ070": "中毒与感染", "INJ080": "溺水与窒息", "INJ090": "声音振动与压力效应",
    "INJ100": "极端温度光与辐射效应", "INJ110": "电击与休克", "INJ120": "多处损伤",
}
KEY3 = ["INJ120", "INJ050", "INJ010"]          # P1, P2, P3
KEY5 = ["INJ120", "INJ050", "INJ010", "INJ020", "INJ030"]
FAT_IND_2024 = ["A", "B", "C", "E", "F", "G", "H", "I", "M", "N", "O"]
B_FLAG_2014 = ["BE", "EL", "FR", "NL", "NO"]
STR_FIELDS = {"geo", "nace", "nace_label"}
INT_FIELDS = {
    "year", "has_data", "flag_b_ge4", "flag_e_ge4", "flag_u_ge4", "valid_ge4",
    "main_ge4", "flag_b_fat", "flag_e_fat", "flag_u_fat", "valid_fat", "main_fat",
    "cy_valid_ge4", "cy_main_ge4", "cy_flag_b_ge4", "cy_valid_fat", "cy_main_fat",
    "cy_flag_b_fat",
}


def r6(x):
    return round(x, 6) if x is not None else None


def r4(x):
    return round(x, 4) if x is not None else None


def med(v):
    return st.median(v) if v else None


def q1q3(v):
    if not v:
        return None, None
    sv = sorted(v)
    n = len(sv)
    return sv[int(0.25 * (n - 1))], sv[int(0.75 * (n - 1))]


def pctl(sv, p):
    sv = sorted(sv)
    return sv[int(p * (len(sv) - 1))]


def norm_cdf(z):
    return 0.5 * (1.0 + erf(z / sqrt(2.0)))


def bh_q(pvals):
    items = sorted([(k, p) for k, p in pvals.items() if p is not None], key=lambda t: t[1])
    m = len(items)
    out = {}
    prev = 1.0
    for i in range(m - 1, -1, -1):
        k, p = items[i]
        q = min(prev, p * m / (i + 1))
        prev = q
        out[k] = round(min(1.0, q), 4)
    for k in pvals:
        if k not in out:
            out[k] = None
    return out


def wilcoxon_signed_rank(diffs):
    d = [x for x in diffs if abs(x) > 1e-12]
    n = len(d)
    if n == 0:
        return {"n_nonzero": 0, "W_plus": None, "z": None, "p_two_sided": None}
    absd = sorted((abs(x), i) for i, x in enumerate(d))
    ranks = {}
    ties = []
    i = 0
    while i < n:
        j = i
        while j + 1 < n and absd[j + 1][0] == absd[i][0]:
            j += 1
        avg = ((i + 1) + (j + 1)) / 2.0
        sz = j - i + 1
        if sz > 1:
            ties.append(sz)
        for k in range(i, j + 1):
            ranks[absd[k][1]] = avg
        i = j + 1
    W = sum(ranks[i] for i, x in enumerate(d) if x > 0)
    mu = n * (n + 1) / 4.0
    var = n * (n + 1) * (2 * n + 1) / 24.0 - sum(t * (t * t - 1) / 48.0 for t in ties)
    if var <= 0:
        z, p = 0.0, 1.0
    else:
        z = (W - mu) / sqrt(var)
        p = 2.0 * (1.0 - norm_cdf(abs(z)))
    return {"n_nonzero": n, "W_plus": round(W, 2), "n_ties": len(ties),
            "z": round(z, 3), "p_two_sided": round(min(1.0, p), 4)}


def perm_mean(diffs, seed=SEED):
    if not diffs:
        return {"n": 0, "p_two_sided": None}
    obs = sum(diffs) / len(diffs)
    rng = random.Random(seed)
    n = len(diffs)
    ge = 0
    for _ in range(BP):
        s = 0.0
        for x in diffs:
            s += -x if rng.random() < 0.5 else x
        if abs(s / n) >= abs(obs) - 1e-15:
            ge += 1
    return {"n": n, "p_two_sided": round((ge + 1) / (BP + 1), 4)}


def perm_median(diffs, seed=SEED):
    if not diffs:
        return {"n": 0, "p_two_sided": None}
    obs = st.median(diffs)
    rng = random.Random(seed + 1)
    n = len(diffs)
    ge = 0
    for _ in range(BP):
        vals = [(-x if rng.random() < 0.5 else x) for x in diffs]
        if abs(st.median(vals)) >= abs(obs) - 1e-15:
            ge += 1
    return {"n": n, "p_two_sided": round((ge + 1) / (BP + 1), 4)}


def sign_test(diffs):
    pos = sum(1 for x in diffs if x > 1e-12)
    neg = sum(1 for x in diffs if x < -1e-12)
    n = pos + neg
    if n == 0:
        return {"n_nonzero": 0, "n_pos": 0, "n_neg": 0, "p_two_sided": None}
    p = 0.0
    for k in range(0, min(pos, neg) + 1):
        p += comb(n, k)
    p = min(1.0, 2.0 * p / (2 ** n))
    return {"n_nonzero": n, "n_pos": pos, "n_neg": neg, "p_two_sided": round(p, 4)}


def test_bundle(diffs, seed=SEED):
    return {
        "n": len(diffs),
        "median": r6(med(diffs)),
        "mean": r6(sum(diffs) / len(diffs)) if diffs else None,
        "wilcoxon": wilcoxon_signed_rank(diffs),
        "permutation": perm_mean(diffs, seed),
        "permutation_median": perm_median(diffs, seed),
        "sign_test": sign_test(diffs),
    }


def cluster_boot_groups(groups, cats, seed=SEED, Bn=B):
    """groups: 国家 -> list[dict(cat -> value)]。整国重抽样，一次抽出的国家供所有 cat 复用。
    返回 {cat: [lo, hi, boot_median]}。"""
    countries = sorted(groups)
    n = len(countries)
    if n == 0:
        return {c: None for c in cats}
    out = {c: [] for c in cats}
    rng = random.Random(seed)
    for _ in range(Bn):
        pick = [countries[rng.randrange(n)] for _ in range(n)]
        for c in cats:
            vals = []
            for g in pick:
                for x in groups[g]:
                    v = x.get(c)
                    if v is not None:
                        vals.append(v)
            out[c].append(st.median(vals) if vals else 0.0)
    return {c: [r6(pctl(out[c], 0.025)), r6(pctl(out[c], 0.975)), r6(st.median(out[c]))] for c in cats}


def wilson(x, n, z=1.959963984540054):
    if n is None or n <= 0 or x is None:
        return None
    p = x / n
    den = 1.0 + z * z / n
    centre = (p + z * z / (2.0 * n)) / den
    half = z * sqrt(p * (1.0 - p) / n + z * z / (4.0 * n * n)) / den
    return max(0.0, centre - half), min(1.0, centre + half)


def weighted_boot(diffs_by_geo, weights_by_geo, seed=SEED, Bn=B):
    geos = sorted(diffs_by_geo)
    n = len(geos)
    if n == 0:
        return None
    obs_num = sum(weights_by_geo[g] * diffs_by_geo[g] for g in geos)
    obs_den = sum(weights_by_geo[g] for g in geos)
    if obs_den <= 0:
        return None
    rng = random.Random(seed)
    boots = []
    for _ in range(Bn):
        pick = [geos[rng.randrange(n)] for _ in range(n)]
        num = sum(weights_by_geo[g] * diffs_by_geo[g] for g in pick)
        den = sum(weights_by_geo[g] for g in pick)
        if den > 0:
            boots.append(num / den)
    return {"mean": r6(obs_num / obs_den), "ci95": [r6(pctl(boots, 0.025)), r6(pctl(boots, 0.975))],
            "boot_mean": r6(med(boots))}


def load_panel():
    rows = []
    with open(PANEL, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            rr = {}
            for k, v in r.items():
                if k in STR_FIELDS:
                    rr[k] = v
                elif k in INT_FIELDS:
                    rr[k] = int(float(v)) if v not in ("", None) else None
                else:
                    rr[k] = None if v in ("", None) else float(v)
            rows.append(rr)
    return rows


def cfield(cat, sev):
    return "c_%s_%s" % (cat.lower(), TAG[sev])


def share(row, cat, sev, denom="s12"):
    tag = TAG[sev]
    if denom == "s12":
        den = row["s12_" + tag]
    elif denom == "s13":
        den = row["s13_" + tag]
    else:
        den = row["t_" + tag]
    if den is None or den <= 0:
        return None
    x = row[cfield(cat, sev)]
    if x is None:
        return None
    return x / den


def total_rows(rows, year=None):
    rs = [r for r in rows if r["nace"] == "TOTAL"]
    if year is not None:
        rs = [r for r in rs if r["year"] == year]
    return rs


def main_rows(rows, year, sev, mode="main", thr=None):
    tag = TAG[sev]
    key = "cy_main_" + tag if mode == "main" else "cy_valid_" + tag
    rs = [r for r in total_rows(rows, year) if r[key] == 1]
    if thr is not None:
        rs = [r for r in rs if r["nsp_" + tag] is not None and r["nsp_" + tag] <= thr + 1e-12]
    return rs


def comp_stats(rs, sev, denom="s12", with_ci=True, seed=SEED, cats=CATS):
    out = {}
    for c in cats:
        pairs = [(r["geo"], share(r, c, sev, denom)) for r in rs]
        pairs = [(g, v) for g, v in pairs if v is not None]
        vals = [v for _, v in pairs]
        q1, q3 = q1q3(vals)
        mn = min(pairs, key=lambda t: t[1]) if pairs else None
        mx = max(pairs, key=lambda t: t[1]) if pairs else None
        out[c] = {
            "n": len(vals), "median": r6(med(vals)), "q1": r6(q1), "q3": r6(q3),
            "min": r6(mn[1]) if mn else None, "min_geo": mn[0] if mn else None,
            "max": r6(mx[1]) if mx else None, "max_geo": mx[0] if mx else None,
        }
    groups = defaultdict(list)
    for r in rs:
        groups[r["geo"]].append({c: share(r, c, sev, denom) for c in cats})
    if with_ci:
        ci = cluster_boot_groups(groups, cats, seed=seed)
        for c in cats:
            out[c]["ci95"] = ci[c][:2] if ci[c] else None
            out[c]["boot_median"] = ci[c][2] if ci[c] else None
    out["n_country_years"] = len(rs)
    out["n_countries"] = len({r["geo"] for r in rs})
    out["countries"] = sorted({r["geo"] for r in rs})
    out["ranked"] = sorted(cats, key=lambda c: out[c]["median"] if out[c]["median"] is not None else -1, reverse=True)
    return out


def wilson_country_level(rs, sev, denom="s12"):
    """2024 FAT 国家层 Wilson 95% 区间，逐国逐类保存，并给各类区间中位数。"""
    countries = {}
    for r in rs:
        rec = {}
        for c in CATS:
            x = r[cfield(c, sev)]
            if denom == "s12":
                n = r["s12_" + TAG[sev]]
            elif denom == "s13":
                n = r["s13_" + TAG[sev]]
            else:
                n = r["t_" + TAG[sev]]
            w = wilson(x, n)
            rec[c] = {
                "x": x, "n": n, "share": r6(share(r, c, sev, denom)),
                "lo": r6(w[0]) if w else None, "hi": r6(w[1]) if w else None,
            }
        countries[r["geo"]] = rec
    summary = {}
    for c in CATS:
        los = [v[c]["lo"] for v in countries.values() if v[c]["lo"] is not None]
        his = [v[c]["hi"] for v in countries.values() if v[c]["hi"] is not None]
        summary[c] = {"lo_median": r6(med(los)), "hi_median": r6(med(his)), "n": len(los)}
    return countries, summary


def paired_stats(rb, rc, sev_b, sev_c, denom="s12", with_tests=True, with_ci=True,
                 seed=SEED, cats=CATS):
    """同国配对差：rc 减 rb。rb 与 rc 各含每个国家至多一行。"""
    fb = {r["geo"]: r for r in rb if share(r, cats[0], sev_b, denom) is not None}
    fc = {r["geo"]: r for r in rc if share(r, cats[0], sev_c, denom) is not None}
    common = sorted(set(fb) & set(fc))
    out = {}
    for c in cats:
        diffs = {}
        for g in common:
            vb = share(fb[g], c, sev_b, denom)
            vc = share(fc[g], c, sev_c, denom)
            if vb is not None and vc is not None:
                diffs[g] = vc - vb
        vals = list(diffs.values())
        q1, q3 = q1q3(vals)
        npos = sum(1 for x in vals if x > 1e-12)
        nneg = sum(1 for x in vals if x < -1e-12)
        nzero = len(vals) - npos - nneg
        mn = min(diffs.items(), key=lambda kv: kv[1]) if diffs else None
        mx = max(diffs.items(), key=lambda kv: kv[1]) if diffs else None
        rec = {
            "n": len(vals), "median": r6(med(vals)), "q1": r6(q1), "q3": r6(q3),
            "n_pos": npos, "n_neg": nneg, "n_zero": nzero,
            "n_up": npos, "n_down": nneg,
            "min": r6(mn[1]) if mn else None, "min_geo": mn[0] if mn else None,
            "max": r6(mx[1]) if mx else None, "max_geo": mx[0] if mx else None,
        }
        groups = {g: [{c: diffs[g]}] for g in diffs}
        if with_ci:
            ci = cluster_boot_groups(groups, [c], seed=seed)[c] if vals else None
            rec["ci95"] = ci[:2] if ci else None
            rec["boot_median"] = ci[2] if ci else None
        if with_tests:
            tb = test_bundle(vals, seed=seed)
            rec["wilcoxon"] = tb["wilcoxon"]
            rec["permutation"] = tb["permutation"]
            rec["permutation_median"] = tb["permutation_median"]
            rec["sign_test"] = tb["sign_test"]
        else:
            rec["wilcoxon"] = wilcoxon_signed_rank(vals)
        out[c] = rec
    if with_tests:
        q = bh_q({c: out[c]["wilcoxon"]["p_two_sided"] for c in cats})
        for c in cats:
            out[c]["q_wilcoxon_bh"] = q[c]
    out["n_pairs"] = len(common)
    out["countries"] = common
    out["dropped"] = sorted(set(fb) ^ set(fc))
    out["ranked_by_median"] = sorted(cats, key=lambda c: out[c]["median"] if out[c]["median"] is not None else -1,
                                     reverse=True)
    return out


def diffs_map(rb, rc, sev_b, sev_c, cat, denom="s12"):
    fb = {r["geo"]: r for r in rb if share(r, cat, sev_b, denom) is not None}
    fc = {r["geo"]: r for r in rc if share(r, cat, sev_c, denom) is not None}
    out = {}
    for g in sorted(set(fb) & set(fc)):
        vb = share(fb[g], cat, sev_b, denom)
        vc = share(fc[g], cat, sev_c, denom)
        if vb is not None and vc is not None:
            out[g] = vc - vb
    return out


def loo_median(diffs):
    if len(diffs) < 2:
        return None
    vals = {}
    for g in sorted(diffs):
        rest = [v for k, v in diffs.items() if k != g]
        vals[g] = r6(med(rest))
    mn = min(vals.items(), key=lambda kv: kv[1])
    mx = max(vals.items(), key=lambda kv: kv[1])
    return {"drop_min": [mn[0], mn[1]], "drop_max": [mx[0], mx[1]],
            "range": [mn[1], mx[1]], "by_country": vals}


def ind_rows(rows, year, sev, mode="row"):
    tag = TAG[sev]
    rs = [r for r in rows if r["year"] == year and r["nace"] != "TOTAL"]
    if mode == "row":
        return [r for r in rs if r["main_" + tag] == 1]
    return [r for r in rs if r["valid_" + tag] == 1 and r["cy_main_" + tag] == 1]


def industry_comp(rs, sev, industries, denom="s12", with_wilson=False):
    out = {}
    for ind in industries:
        sub = [r for r in rs if r["nace"] == ind]
        cnts = [r["t_" + TAG[sev]] for r in sub if r["t_" + TAG[sev]] is not None]
        rec = {
            "n": len({r["geo"] for r in sub}),
            "countries": sorted({r["geo"] for r in sub}),
            "count_median": r6(med(cnts)),
            "count_min": r6(min(cnts)) if cnts else None,
            "count_max": r6(max(cnts)) if cnts else None,
            "lt10": sum(1 for x in cnts if x < 10),
            "lt20": sum(1 for x in cnts if x < 20),
            "n_countries": len(cnts),
        }
        cats = {}
        for c in CATS:
            vals = [share(r, c, sev, denom) for r in sub]
            vals = [v for v in vals if v is not None]
            q1, q3 = q1q3(vals)
            cats[c] = {"n": len(vals), "median": r6(med(vals)), "q1": r6(q1), "q3": r6(q3),
                       "min": r6(min(vals)) if vals else None, "max": r6(max(vals)) if vals else None}
            if with_wilson and sev == "FAT":
                los, his = [], []
                for r in sub:
                    x = r[cfield(c, sev)]
                    n = r["s12_" + TAG[sev]] if denom == "s12" else (r["t_" + TAG[sev]] if denom == "total" else r["s13_" + TAG[sev]])
                    w = wilson(x, n)
                    if w:
                        los.append(w[0])
                        his.append(w[1])
                cats[c]["wilson_lo_med"] = r6(med(los)) if los else None
                cats[c]["wilson_hi_med"] = r6(med(his)) if his else None
        rec["cats"] = cats
        ranked = sorted(CATS, key=lambda c: cats[c]["median"] if cats[c]["median"] is not None else -1, reverse=True)
        rec["ranked"] = ranked
        rec["top1"], rec["top2"] = ranked[0], ranked[1]
        rec["top1_median"] = cats[ranked[0]]["median"]
        rec["top2_median"] = cats[ranked[1]]["median"]
        gap = (rec["top1_median"] or 0.0) - (rec["top2_median"] or 0.0)
        rec["top_gap"] = r6(gap)
        rec["tie_top_two"] = bool(gap < 0.05)
        out[ind] = rec
    return out


def load_eu27():
    d = json.load(open(CACHE, encoding="utf-8"))
    sizes = d["size"]
    idx = {k: list(v["category"]["index"].keys()) for k, v in d["dimension"].items()}

    def get(geo, nace, inj, sev, time):
        pos = [idx["freq"].index("A"), idx["nace_r2"].index(nace), idx["injury"].index(inj),
               idx["severity"].index(sev), idx["unit"].index("NR"), idx["geo"].index(geo),
               idx["time"].index(time)]
        flat = 0
        for p, s in zip(pos, sizes):
            flat = flat * s + p
        return d["value"].get(str(flat))

    out = {}
    for year in ("2014", "2024"):
        for sev in SEVS:
            counts = {c: get("EU27_2020", "TOTAL", c, sev, year) for c in CATS}
            oth = get("EU27_2020", "TOTAL", "OTH", sev, year)
            unk = get("EU27_2020", "TOTAL", "UNK", sev, year)
            tot = get("EU27_2020", "TOTAL", "TOTAL", sev, year)
            s12 = sum(v for v in counts.values() if v is not None)
            rec = {"total": tot, "s12": s12, "oth": oth, "unk": unk,
                   "nsp": r6(unk / tot) if tot else None,
                   "share_s12": {c: r6(counts[c] / s12) if (counts[c] is not None and s12) else None for c in CATS},
                   "share_total": {c: r6(counts[c] / tot) if (counts[c] is not None and tot) else None for c in CATS}}
            out["%s_%s" % (year, sev)] = rec
    return out


def pct(x, nd=2):
    return ("%." + str(nd) + "f%%") % (x * 100.0) if x is not None else "-"


def pp(x, nd=2):
    return ("%+." + str(nd) + "f pp") % (x * 100.0) if x is not None else "-"


def ci_txt(ci, as_pct=True):
    if not ci:
        return "-"
    lo, hi = ci
    if as_pct:
        return "%s to %s" % (pct(lo), pct(hi))
    return "%s to %s" % (pp(lo), pp(hi))


def fp(p):
    if p is None:
        return "-"
    if p < 0.0001:
        return "<0.0001"
    return "%.4f" % p


def fq(q):
    if q is None:
        return "-"
    return "<0.0001" if q < 0.0001 else "%.4f" % q


def main():
    rows = load_panel()
    A = {"violations": []}

    def ok(cond, name):
        A.setdefault("checks", []).append([name, bool(cond)])
        if not cond:
            A["violations"].append(name)

    # ---------------- 表 1 样本流 ----------------
    c_rows = total_rows(rows)
    flow = {"grid_rows": len(rows), "grid_countries": len({r["geo"] for r in rows}),
            "grid_years": sorted({r["year"] for r in rows}),
            "grid_nace": len({r["nace"] for r in rows}),
            "total_rows": len(c_rows),
            "has_data_by_year": {str(y): sum(1 for r in c_rows if r["year"] == y and r["has_data"] == 1) for y in (2014, 2024)},
            "uk_2024_no_data_rows": sum(1 for r in rows if r["geo"] == "UK" and r["year"] == 2024 and r["has_data"] == 0),
            "by_year_sev": {}}
    for year in (2014, 2024):
        for sev in SEVS:
            tag = TAG[sev]
            sub = [r for r in c_rows if r["year"] == year]
            has = [r for r in sub if r["t_" + tag] is not None and r["t_" + tag] > 0]
            valid = [r for r in sub if r["cy_valid_" + tag] == 1]
            mainset = [r for r in valid if r["cy_main_" + tag] == 1]
            thr10 = [r for r in mainset if r["nsp_" + tag] is not None and r["nsp_" + tag] <= 0.10 + 1e-12]
            thr5 = [r for r in mainset if r["nsp_" + tag] is not None and r["nsp_" + tag] <= 0.05 + 1e-12]
            ge20 = [r for r in mainset if r["t_" + tag] >= 20]
            ge10 = [r for r in mainset if r["t_" + tag] >= 10]
            valid_unk = [r["nsp_" + tag] for r in valid if r["nsp_" + tag] is not None]
            unk_rec = {"n": len(valid_unk), "median": r6(med(valid_unk)), "q1": r6(q1q3(valid_unk)[0]),
                       "q3": r6(q1q3(valid_unk)[1]), "max": r6(max(valid_unk)) if valid_unk else None,
                       "max_geo": max(valid, key=lambda r: r["nsp_" + tag])["geo"] if valid else None,
                       "n_gt10": sum(1 for v in valid_unk if v > 0.10 + 1e-12),
                       "n_gt20": sum(1 for v in valid_unk if v > 0.20 + 1e-12),
                       "countries_gt10": sorted([r["geo"] for r in valid if r["nsp_" + tag] is not None and r["nsp_" + tag] > 0.10 + 1e-12])}
            flow["by_year_sev"]["%s_%s" % (year, sev)] = {
                "has_total": len(has), "valid": len(valid), "main": len(mainset),
                "thr10": len(thr10), "thr5": len(thr5), "fat_ge20": len(ge20), "fat_ge10": len(ge10),
                "main_countries": sorted(r["geo"] for r in mainset),
                "excluded_from_valid": sorted([r["geo"] for r in valid if r["cy_main_" + tag] != 1]),
                "excluded_from_has": sorted([r["geo"] for r in has if r["cy_main_" + tag] != 1]),
                "invalid_with_data": sorted([r["geo"] for r in has if r["cy_valid_" + tag] != 1]),
                "unk": unk_rec,
            }

    ok(flow["grid_rows"] == 1364 and flow["total_rows"] == 62, "grid rows 1364 / total rows 62")
    fs = flow["by_year_sev"]
    ok((fs["2014_D_GE4"]["main"], fs["2014_FAT"]["main"], fs["2024_D_GE4"]["main"], fs["2024_FAT"]["main"]) == (28, 25, 28, 20),
       "main sample sizes 28/25/28/20")
    ok((fs["2014_D_GE4"]["thr10"], fs["2014_FAT"]["thr10"], fs["2024_D_GE4"]["thr10"], fs["2024_FAT"]["thr10"]) == (27, 18, 26, 19),
       "thr10 sizes 27/18/26/19")
    ok((fs["2014_D_GE4"]["thr5"], fs["2014_FAT"]["thr5"], fs["2024_D_GE4"]["thr5"], fs["2024_FAT"]["thr5"]) == (25, 16, 25, 14),
       "thr5 sizes 25/16/25/14")
    ok(fs["2024_FAT"]["invalid_with_data"] == ["IE", "LU"], "2024 FAT invalid IE LU")
    ok(fs["2014_D_GE4"]["excluded_from_valid"] == ["CH", "NO", "SE"], "2014 D_GE4 excl CH NO SE")
    ok(fs["2014_FAT"]["excluded_from_valid"] == ["CH", "DK", "FR", "LU", "NO", "SE"], "2014 FAT excl list")
    ok(fs["2024_D_GE4"]["excluded_from_valid"] == ["CH", "NO"], "2024 D_GE4 excl CH NO")
    ok(fs["2024_FAT"]["excluded_from_has"] == ["BE", "CH", "CZ", "DK", "FR", "HR", "IE", "IT", "LU", "NO"],
       "2024 FAT excluded from has list")
    ok(sorted([r["geo"] for r in c_rows if r["year"] == 2014 and r["cy_flag_b_ge4"] == 1]) == B_FLAG_2014,
       "2014 b flag 5 countries")
    ok(sum(1 for r in c_rows if r["year"] == 2024 and r["cy_flag_b_fat"] == 1) == 0, "2024 no b flags")

    # ---------------- 表 2 国家层面构成 ----------------
    comp = {}
    for year in (2014, 2024):
        for sev in SEVS:
            rs = main_rows(rows, year, sev)
            comp["%s_%s" % (year, sev)] = comp_stats(rs, sev, "s12", with_ci=True, seed=SEED)

    c24 = comp["2024_D_GE4"]
    c24f = comp["2024_FAT"]
    c14 = comp["2014_D_GE4"]
    c14f = comp["2014_FAT"]
    ok(abs(c24["INJ010"]["median"] - 0.4181) < 1e-4 and abs(c24["INJ030"]["median"] - 0.2540) < 1e-4
       and abs(c24["INJ020"]["median"] - 0.1816) < 1e-4 and abs(c24["INJ050"]["median"] - 0.0287) < 1e-4
       and abs(c24["INJ120"]["median"] - 0.0149) < 1e-4, "2024 D_GE4 medians match stage1")
    ok(abs(c24f["INJ120"]["median"] - 0.4513) < 1e-4 and abs(c24f["INJ050"]["median"] - 0.2468) < 1e-4
       and abs(c24f["INJ020"]["median"] - 0.0645) < 1e-4 and abs(c24f["INJ080"]["median"] - 0.0490) < 1e-4
       and abs(c24f["INJ010"]["median"] - 0.0334) < 1e-4, "2024 FAT medians match stage1")
    ok(abs(c14["INJ010"]["median"] - 0.4126) < 1e-4 and abs(c14["INJ030"]["median"] - 0.2544) < 1e-4
       and abs(c14["INJ020"]["median"] - 0.1758) < 1e-4 and abs(c14["INJ050"]["median"] - 0.0490) < 1e-4
       and abs(c14["INJ120"]["median"] - 0.0085) < 1e-4, "2014 D_GE4 medians match stage1")
    ok(abs(c14f["INJ120"]["median"] - 0.3846) < 1e-4 and abs(c14f["INJ050"]["median"] - 0.3008) < 1e-4
       and abs(c14f["INJ080"]["median"] - 0.0714) < 1e-4 and abs(c14f["INJ020"]["median"] - 0.0625) < 1e-4
       and abs(c14f["INJ010"]["median"] - 0.0262) < 1e-4, "2014 FAT medians match stage1")

    # ---------------- 表 3 同国同年 FAT 减 D_GE4 配对差 ----------------
    paired = {}
    for year in (2014, 2024):
        rb = main_rows(rows, year, "D_GE4")
        rc = main_rows(rows, year, "FAT")
        paired[str(year)] = paired_stats(rb, rc, "D_GE4", "FAT", "s12", with_tests=True, with_ci=True, seed=SEED)
    p24 = paired["2024"]
    p14 = paired["2014"]
    ok(p24["n_pairs"] == 20 and p14["n_pairs"] == 25, "paired n 20 / 25")
    ok(abs(p24["INJ010"]["median"] + 0.3873) < 1e-4 and p24["INJ010"]["n_pos"] == 1 and p24["INJ010"]["n_neg"] == 19,
       "2024 paired INJ010 -38.73 1/19")
    ok(abs(p24["INJ050"]["median"] - 0.1996) < 1e-4 and p24["INJ050"]["n_pos"] == 18 and p24["INJ050"]["n_neg"] == 2,
       "2024 paired INJ050 +19.96 18/2")
    ok(abs(p24["INJ120"]["median"] - 0.4475) < 1e-4 and p24["INJ120"]["n_pos"] == 17 and p24["INJ120"]["n_neg"] == 1
       and p24["INJ120"]["n_zero"] == 2, "2024 paired INJ120 +44.75 17/1/2")
    ok(abs(p24["INJ030"]["median"] + 0.2088) < 1e-4, "2024 paired INJ030 -20.88")
    ok(p14["n_pairs"] == 25 and abs(p14["INJ120"]["median"] - 0.3834) < 1e-4 and abs(p14["INJ050"]["median"] - 0.2470) < 1e-4
       and abs(p14["INJ010"]["median"] + 0.3805) < 1e-4, "2014 paired key values")

    # FAT 计数门槛子集（国家层）
    thr_subsets = {}
    for year in (2014, 2024):
        rb = main_rows(rows, year, "D_GE4")
        rc = main_rows(rows, year, "FAT")
        for thr in (20, 10):
            rc_t = [r for r in rc if r["t_fat"] is not None and r["t_fat"] >= thr]
            thr_subsets["%s_ge%d" % (year, thr)] = paired_stats(rb, rc_t, "D_GE4", "FAT", "s12",
                                                               with_tests=False, with_ci=True, seed=SEED)
    ok(thr_subsets["2024_ge20"]["n_pairs"] == 15 and thr_subsets["2024_ge10"]["n_pairs"] == 17, "2024 FAT ge20 15 pairs ge10 17 pairs")
    ok(thr_subsets["2014_ge20"]["n_pairs"] == 21 and thr_subsets["2014_ge10"]["n_pairs"] == 22, "2014 FAT ge20 21 pairs ge10 22 pairs")

    # ---------------- 表 4 2014 至 2024 全国层同国配对变化 ----------------
    change = {}
    for sev in SEVS:
        r14 = main_rows(rows, 2014, sev)
        r24 = main_rows(rows, 2024, sev)
        change[sev] = paired_stats(r14, r24, sev, sev, "s12", with_tests=True, with_ci=True, seed=SEED)
    ch_g = change["D_GE4"]
    ch_f = change["FAT"]
    ok(ch_g["n_pairs"] == 27 and ch_f["n_pairs"] == 19, "change n 27 / 19")
    ok(abs(ch_g["INJ010"]["median"] - 0.0206) < 1e-4 and ch_g["INJ010"]["n_up"] == 17 and ch_g["INJ010"]["n_down"] == 10,
       "change D_GE4 INJ010 +2.06 17/10")
    ok(abs(ch_g["INJ050"]["median"] + 0.0066) < 1e-4 and ch_g["INJ050"]["n_up"] == 8 and ch_g["INJ050"]["n_down"] == 19,
       "change D_GE4 INJ050 -0.66 8/19")
    ok(abs(ch_f["INJ120"]["median"] - 0.0597) < 1e-4 and ch_f["INJ120"]["n_up"] == 12 and ch_f["INJ120"]["n_down"] == 4,
       "change FAT INJ120 +5.97 12/4")
    ok(abs(ch_f["INJ050"]["median"] + 0.0318) < 1e-4 and ch_f["INJ050"]["n_up"] == 8 and ch_f["INJ050"]["n_down"] == 11,
       "change FAT INJ050 -3.18 8/11")
    ok(abs(ch_f["INJ010"]["median"] - 0.0117) < 1e-4 and ch_f["INJ010"]["n_up"] == 14 and ch_f["INJ010"]["n_down"] == 3,
       "change FAT INJ010 +1.17 14/3")

    # ---------------- 表 5 行业层 D_GE4 构成谱 ----------------
    ind_dge4 = {}
    for year in (2014, 2024):
        rs = ind_rows(rows, year, "D_GE4", "row")
        inds = sorted({r["nace"] for r in rs})
        ind_dge4[str(year)] = industry_comp(rs, "D_GE4", inds, "s12", with_wilson=False)
    inds24 = sorted(ind_dge4["2024"].keys())
    ok(inds24 == [chr(ord("A") + i) for i in range(21)], "D_GE4 21 industries A-U")
    ok(abs(ind_dge4["2024"]["C"]["cats"]["INJ010"]["median"] - 0.4645) < 1e-4, "industry C INJ010 46.45%")
    ok(abs(ind_dge4["2024"]["O"]["cats"]["INJ030"]["median"] - 0.3742) < 1e-4
       or abs(ind_dge4["2024"]["O"]["cats"]["INJ030"]["median"] - 0.374) < 1e-3, "industry O INJ030 ~37.42%")

    # ---------------- 表 6 行业层 FAT 构成谱与行业配对差 ----------------
    fat_rows_24 = ind_rows(rows, 2024, "FAT", "row")
    fat_inds_all = sorted({r["nace"] for r in fat_rows_24})
    n_by_ind = {ind: len({r["geo"] for r in fat_rows_24 if r["nace"] == ind}) for ind in fat_inds_all}
    fat_inds_11 = sorted([k for k, v in n_by_ind.items() if v >= 10])
    ok(fat_inds_11 == FAT_IND_2024, "FAT qualifying 11 industries")
    fat_ind_n = {k: n_by_ind[k] for k in FAT_IND_2024}
    ok(fat_ind_n == {"A": 17, "B": 10, "C": 20, "E": 12, "F": 18, "G": 13, "H": 19, "I": 13, "M": 11, "N": 16, "O": 15},
       "FAT industry n counts")
    ind_fat_24 = industry_comp(fat_rows_24, "FAT", FAT_IND_2024, "s12", with_wilson=True)
    fat_rows_14 = ind_rows(rows, 2014, "FAT", "row")
    fat_inds_14 = sorted([k for k in FAT_IND_2024 if any(r["nace"] == k for r in fat_rows_14)])
    ind_fat_14 = industry_comp(fat_rows_14, "FAT", fat_inds_14, "s12", with_wilson=False)

    # 行业层配对差 P4 与 P5：11 个达标行业全检验，其余行业只描述
    ind_pair = {}
    ge4_rows_24 = ind_rows(rows, 2024, "D_GE4", "row")
    all_inds_21 = sorted({r["nace"] for r in ge4_rows_24})
    for ind in all_inds_21:
        rb = [r for r in ge4_rows_24 if r["nace"] == ind]
        rc = [r for r in fat_rows_24 if r["nace"] == ind]
        if ind in FAT_IND_2024:
            rec = paired_stats(rb, rc, "D_GE4", "FAT", "s12", with_tests=True, with_ci=True, seed=SEED,
                               cats=["INJ010", "INJ120"])
        else:
            rec = paired_stats(rb, rc, "D_GE4", "FAT", "s12", with_tests=False, with_ci=False, seed=SEED,
                               cats=["INJ010", "INJ120"])
        ind_pair[ind] = rec
    # 11 行业族内 BH q（分 INJ010 与 INJ120 两族）
    for cat in ("INJ010", "INJ120"):
        q = bh_q({ind: ind_pair[ind][cat]["wilcoxon"]["p_two_sided"] for ind in FAT_IND_2024})
        for ind in FAT_IND_2024:
            ind_pair[ind][cat]["q_industry_bh"] = q[ind]

    # ---------------- 表 7 国家间离散度与 UNK ----------------
    dispersion = {}
    for year in (2014, 2024):
        for sev in SEVS:
            rs = main_rows(rows, year, sev)
            rec = {}
            for c in CATS:
                g = comp["%s_%s" % (year, sev)][c]
                rec[c] = {k: g[k] for k in ("n", "median", "q1", "q3", "min", "min_geo", "max", "max_geo")}
                rec[c]["range_pp"] = r6(g["max"] - g["min"]) if g["max"] is not None and g["min"] is not None else None
                rec[c]["iqr_pp"] = r6(g["q3"] - g["q1"]) if g["q3"] is not None and g["q1"] is not None else None
            dispersion["%s_%s" % (year, sev)] = rec
    wilson_fat_country, wilson_fat_summary = wilson_country_level(main_rows(rows, 2024, "FAT"), "FAT", "s12")

    # ---------------- 表 8 敏感性 ----------------
    sens = {}

    # 1 分母替换 s13 与 TOTAL
    den_sens = {}
    for year in (2014, 2024):
        for sev in SEVS:
            rs = main_rows(rows, year, sev)
            rec = {}
            for den in ("s13", "total"):
                cs = comp_stats(rs, sev, den, with_ci=False, cats=KEY5)
                rec[den + "_key_medians"] = {c: cs[c]["median"] for c in KEY5}
            den_sens["%s_%s" % (year, sev)] = rec
    # 配对差在 s13 与 TOTAL 分母
    den_pairs = {}
    for year in (2014, 2024):
        rb = main_rows(rows, year, "D_GE4")
        rc = main_rows(rows, year, "FAT")
        rec = {}
        for den in ("s13", "total"):
            ps = paired_stats(rb, rc, "D_GE4", "FAT", den, with_tests=False, with_ci=True, seed=SEED, cats=KEY3)
            rec[den] = {c: {k: ps[c][k] for k in ("n", "median", "q1", "q3", "n_pos", "n_neg", "ci95", "wilcoxon")} for c in KEY3}
        den_pairs[str(year)] = rec
    sens["denominator"] = {"composition_key_medians": den_sens, "paired_key": den_pairs}

    # 2 UNK 阈值 10% 与 5%
    unk_sens = {}
    for year in (2014, 2024):
        for thr in (0.10, 0.05):
            key = "%s_thr%02d" % (year, int(round(thr * 100)))
            ge4 = main_rows(rows, year, "D_GE4", thr=thr)
            fat = main_rows(rows, year, "FAT", thr=thr)
            ps = paired_stats(fat, ge4, "FAT", "D_GE4", "s12", with_tests=False, with_ci=True, seed=SEED, cats=KEY3)
            # 注意方向为 D_GE4 减 FAT，转回 FAT 减 D_GE4
            rec_pair = {}
            for c in KEY3:
                rec_pair[c] = {"n": ps[c]["n"], "median": r6(-ps[c]["median"]) if ps[c]["median"] is not None else None,
                               "ci95": [r6(-ps[c]["ci95"][1]), r6(-ps[c]["ci95"][0])] if ps[c]["ci95"] else None,
                               "n_pos": ps[c]["n_neg"], "n_neg": ps[c]["n_pos"]}
            unk_sens[key] = {
                "n_ge4": len(ge4), "n_fat": len(fat),
                "ge4_medians": {c: r6(med([share(r, c, "D_GE4") for r in ge4])) for c in KEY5},
                "fat_medians": {c: r6(med([share(r, c, "FAT") for r in fat])) for c in KEY5},
                "paired_fat_minus_ge4": rec_pair,
            }
    sens["unk_threshold"] = unk_sens

    # 3 FAT 计数门槛 TOTAL >= 20 与 >= 10（国家层构成与配对差）
    fat_thr_sens = {}
    for year in (2014, 2024):
        rc = main_rows(rows, year, "FAT")
        rb = main_rows(rows, year, "D_GE4")
        for thr in (20, 10):
            rc_t = [r for r in rc if r["t_fat"] is not None and r["t_fat"] >= thr]
            cs = comp_stats(rc_t, "FAT", "s12", with_ci=False, cats=KEY5)
            ps = paired_stats(rb, rc_t, "D_GE4", "FAT", "s12", with_tests=False, with_ci=True, seed=SEED, cats=KEY3)
            fat_thr_sens["%s_ge%d" % (year, thr)] = {
                "n_fat": len(rc_t),
                "fat_medians": {c: cs[c]["median"] for c in KEY5},
                "paired": {c: {k: ps[c][k] for k in ("n", "median", "q1", "q3", "n_pos", "n_neg", "ci95", "wilcoxon")} for c in KEY3},
            }
    sens["fat_count_threshold"] = fat_thr_sens

    # 4 2014 b 旗标五国剔除
    b_sens = {}
    for sev in SEVS:
        r14 = [r for r in main_rows(rows, 2014, sev) if r["cy_flag_b_" + TAG[sev]] == 0]
        cs = comp_stats(r14, sev, "s12", with_ci=False, cats=KEY5)
        b_sens["%s_2014_excl_b" % sev] = {"n": len(r14), "countries": sorted(r["geo"] for r in r14),
                                         "medians": {c: cs[c]["median"] for c in KEY5}}
    for year in (2014, 2024):
        rb = [r for r in main_rows(rows, year, "D_GE4") if r["cy_flag_b_ge4"] == 0]
        rc = [r for r in main_rows(rows, year, "FAT") if r["cy_flag_b_fat"] == 0]
        ps = paired_stats(rb, rc, "D_GE4", "FAT", "s12", with_tests=False, with_ci=True, seed=SEED, cats=KEY3)
        b_sens["paired_%d_excl_b" % year] = {c: {k: ps[c][k] for k in ("n", "median", "q1", "q3", "n_pos", "n_neg", "ci95", "wilcoxon")} for c in KEY3}
        b_sens["paired_%d_excl_b" % year]["n_pairs"] = ps["n_pairs"]
    for sev in SEVS:
        r14 = [r for r in main_rows(rows, 2014, sev) if r["cy_flag_b_" + TAG[sev]] == 0]
        r24 = main_rows(rows, 2024, sev)
        ps = paired_stats(r14, r24, sev, sev, "s12", with_tests=False, with_ci=True, seed=SEED, cats=KEY5)
        b_sens["change_%s_excl_b" % sev] = {"n_pairs": ps["n_pairs"],
                                           "by_cat": {c: {k: ps[c][k] for k in ("n", "median", "q1", "q3", "n_up", "n_down", "ci95", "wilcoxon")} for c in KEY5}}
    sens["b_flag_2014_exclusion"] = b_sens

    # 5 固定共同国家面板
    fixed = {}
    for sev in SEVS:
        a = {r["geo"] for r in main_rows(rows, 2014, sev)}
        b = {r["geo"] for r in main_rows(rows, 2024, sev)}
        common = sorted(a & b)
        r24 = [r for r in main_rows(rows, 2024, sev) if r["geo"] in common]
        r14 = [r for r in main_rows(rows, 2014, sev) if r["geo"] in common]
        cs24 = comp_stats(r24, sev, "s12", with_ci=False, cats=KEY5)
        cs14 = comp_stats(r14, sev, "s12", with_ci=False, cats=KEY5)
        fixed[sev] = {"n_2014": len(a), "n_2024": len(b), "n_common": len(common), "common": common,
                      "medians_2024": {c: cs24[c]["median"] for c in KEY5},
                      "medians_2014": {c: cs14[c]["median"] for c in KEY5},
                      "full_main_medians_2024": {c: comp["2024_" + sev][c]["median"] for c in KEY5},
                      "full_main_medians_2014": {c: comp["2014_" + sev][c]["median"] for c in KEY5}}
    sens["fixed_common_panel"] = fixed

    # 6 留一国家（2024 P1 至 P3 配对差，以及配对变化）
    loo = {}
    rb24 = main_rows(rows, 2024, "D_GE4")
    rc24 = main_rows(rows, 2024, "FAT")
    loo["paired_2024"] = {c: loo_median(diffs_map(rb24, rc24, "D_GE4", "FAT", c)) for c in KEY3}
    rb14 = main_rows(rows, 2014, "D_GE4")
    rc14 = main_rows(rows, 2014, "FAT")
    loo["paired_2014"] = {c: loo_median(diffs_map(rb14, rc14, "D_GE4", "FAT", c)) for c in KEY3}
    for sev in SEVS:
        r14 = main_rows(rows, 2014, sev)
        r24 = main_rows(rows, 2024, sev)
        loo["change_" + sev] = {c: loo_median(diffs_map(r14, r24, sev, sev, c)) for c in KEY5}
    # 2024 年 FAT 主样本 20 国相对 2014 年 25 国新增与被筛国家的集合差
    fat14 = set(r["geo"] for r in main_rows(rows, 2014, "FAT"))
    fat24 = set(r["geo"] for r in main_rows(rows, 2024, "FAT"))
    loo["fat_country_set_diff"] = {"common": sorted(fat14 & fat24), "only_2014": sorted(fat14 - fat24),
                                   "only_2024": sorted(fat24 - fat14)}
    sens["leave_one_country"] = loo

    # 7 行业层筛选口径对照（行级 main 对 国家年 cy_main）
    filter_compare = {}
    for sev, inds in (("D_GE4", all_inds_21), ("FAT", FAT_IND_2024)):
        row = ind_rows(rows, 2024, sev, "row")
        cy = ind_rows(rows, 2024, sev, "cy")
        a = industry_comp(row, sev, inds, "s12")
        b = industry_comp(cy, sev, inds, "s12")
        per = {}
        for ind in inds:
            per[ind] = {"n_row": a[ind]["n"], "n_cy": b[ind]["n"],
                        "row_INJ010": a[ind]["cats"]["INJ010"]["median"], "cy_INJ010": b[ind]["cats"]["INJ010"]["median"],
                        "row_INJ120": a[ind]["cats"]["INJ120"]["median"], "cy_INJ120": b[ind]["cats"]["INJ120"]["median"],
                        "row_top1": a[ind]["top1"], "cy_top1": b[ind]["top1"]}
        diffs_inj010 = [abs(per[i]["row_INJ010"] - per[i]["cy_INJ010"]) for i in inds if per[i]["row_INJ010"] is not None and per[i]["cy_INJ010"] is not None]
        diffs_inj120 = [abs(per[i]["row_INJ120"] - per[i]["cy_INJ120"]) for i in inds if per[i]["row_INJ120"] is not None and per[i]["cy_INJ120"] is not None]
        filter_compare[sev] = {
            "industries": inds,
            "max_abs_diff_INJ010": r6(max(diffs_inj010)) if diffs_inj010 else None,
            "max_abs_diff_INJ120": r6(max(diffs_inj120)) if diffs_inj120 else None,
            "top1_changed": [i for i in inds if per[i]["row_top1"] != per[i]["cy_top1"]],
            "per_industry": per,
        }
    sens["industry_filter_compare"] = filter_compare

    # 8 行业层 FAT 2014 与 2024 两年合并谱
    pooled_fat = {}
    r14_f = ind_rows(rows, 2014, "FAT", "row")
    for ind in FAT_IND_2024:
        sub = [r for r in fat_rows_24 if r["nace"] == ind] + [r for r in r14_f if r["nace"] == ind]
        sums = {c: sum((r[cfield(c, "FAT")] or 0.0) for r in sub) for c in CATS}
        s12 = sum(sums.values())
        shares = {c: r6(sums[c] / s12) if s12 > 0 else None for c in CATS}
        ranked = sorted(CATS, key=lambda c: shares[c] if shares[c] is not None else -1, reverse=True)
        pooled_fat[ind] = {"n_rows": len(sub), "s12": s12, "shares": shares,
                           "top1": ranked[0], "top2": ranked[1],
                           "top_gap_pp": r6((shares[ranked[0]] - shares[ranked[1]]) * 100.0) if s12 else None,
                           "INJ120": shares["INJ120"], "INJ050": shares["INJ050"], "INJ010": shares["INJ010"]}
    sens["industry_fat_pooled_2014_2024"] = pooled_fat

    # 9 计数加权配对差均值（权重为 FAT TOTAL）
    weighted = {}
    for year in (2014, 2024):
        rb = main_rows(rows, year, "D_GE4")
        rc = main_rows(rows, year, "FAT")
        wmap = {r["geo"]: r["t_fat"] for r in rc}
        rec = {}
        for c in KEY3:
            dm = diffs_map(rb, rc, "D_GE4", "FAT", c)
            wb = weighted_boot(dm, wmap, seed=SEED)
            rec[c] = {"equal_weight_median": r6(med(list(dm.values()))) if dm else None,
                      "weighted_mean": wb["mean"] if wb else None,
                      "weighted_ci95": wb["ci95"] if wb else None,
                      "n": len(dm)}
        weighted["paired_%d" % year] = rec
    # 配对变化计数加权
    for sev in SEVS:
        r14 = main_rows(rows, 2014, sev)
        r24 = main_rows(rows, 2024, sev)
        wmap = {r["geo"]: r["t_" + TAG[sev]] for r in r24}
        rec = {}
        for c in KEY5:
            dm = diffs_map(r14, r24, sev, sev, c)
            wb = weighted_boot(dm, wmap, seed=SEED)
            rec[c] = {"equal_weight_median": r6(med(list(dm.values()))) if dm else None,
                      "weighted_mean": wb["mean"] if wb else None,
                      "weighted_ci95": wb["ci95"] if wb else None, "n": len(dm)}
        weighted["change_" + sev] = rec
    sens["count_weighted"] = weighted

    # 10 EU27_2020 基准
    eu27 = load_eu27()
    eu27_cmp = {}
    for year in (2014, 2024):
        for sev in SEVS:
            bench = eu27["%s_%s" % (year, sev)]
            main_med = comp["%s_%s" % (year, sev)]
            eu27_cmp["%s_%s" % (year, sev)] = {
                "eu27_share_s12": {c: bench["share_s12"][c] for c in KEY5},
                "eu27_share_total": {c: bench["share_total"][c] for c in KEY5},
                "eu27_nsp": bench["nsp"], "eu27_s12": bench["s12"], "eu27_total": bench["total"],
                "main_median": {c: main_med[c]["median"] for c in KEY5},
                "diff_main_minus_eu27_pp": {c: r6((main_med[c]["median"] - bench["share_s12"][c]) * 100.0)
                                            if main_med[c]["median"] is not None and bench["share_s12"][c] is not None else None
                                            for c in KEY5},
            }
    sens["eu27_benchmark"] = eu27_cmp

    # 11 首位类型并列规则敏感性（全有效样本，不设 UNK 门槛）
    tie_sens = {}
    for sev, inds in (("D_GE4", all_inds_21), ("FAT", FAT_IND_2024)):
        valid_rows_ind = ind_rows(rows, 2024, sev, "valid") if False else None
        # 全有效样本：valid_SEV 行业行，不设 UNK 门槛
        rs_valid = [r for r in rows if r["year"] == 2024 and r["nace"] != "TOTAL" and r["valid_" + TAG[sev]] == 1]
        comp_valid = industry_comp(rs_valid, sev, inds, "s12")
        main_ind = ind_dge4["2024"] if sev == "D_GE4" else ind_fat_24
        rec = {}
        for ind in inds:
            rec[ind] = {"main_top1": main_ind[ind]["top1"], "main_top2": main_ind[ind]["top2"],
                        "main_top_gap": main_ind[ind]["top_gap"],
                        "valid_top1": comp_valid[ind]["top1"], "valid_top2": comp_valid[ind]["top2"],
                        "valid_top_gap": comp_valid[ind]["top_gap"],
                        "valid_n": comp_valid[ind]["n"],
                        "top1_changed": main_ind[ind]["top1"] != comp_valid[ind]["top1"]}
        tie_sens[sev] = {"per_industry": rec,
                         "top1_changed": [i for i in inds if rec[i]["top1_changed"]],
                         "tie_main": [i for i in inds if main_ind[i]["tie_top_two"]],
                         "tie_valid": [i for i in inds if comp_valid[i]["tie_top_two"]]}
    sens["leading_type_allvalid_sensitivity"] = tie_sens

    # 12 DE、IS、IT 剔除
    ex_dii = {}
    rb24_all = main_rows(rows, 2024, "D_GE4")
    rc24_all = main_rows(rows, 2024, "FAT")
    dii = {"DE", "IS", "IT"}
    rb24_ex = [r for r in rb24_all if r["geo"] not in dii]
    rc24_ex = [r for r in rc24_all if r["geo"] not in dii]
    for sev, rs in (("D_GE4", rb24_ex), ("FAT", rc24_ex)):
        cs = comp_stats(rs, sev, "s12", with_ci=False, cats=KEY5)
        ex_dii["comp_%s" % sev] = {"n": len(rs), "medians": {c: cs[c]["median"] for c in KEY5}}
    ps = paired_stats(rb24_ex, rc24_ex, "D_GE4", "FAT", "s12", with_tests=False, with_ci=True, seed=SEED, cats=KEY3)
    ex_dii["paired_2024"] = {"n_pairs": ps["n_pairs"],
                             "by_cat": {c: {k: ps[c][k] for k in ("n", "median", "q1", "q3", "n_pos", "n_neg", "ci95", "wilcoxon")} for c in KEY3}}
    sens["exclude_DE_IS_IT"] = ex_dii

    # ---------------- 图源数据 ----------------
    fig_src = {
        "figure1": {"sample_flow": flow},
        "figure2": {"2024_D_GE4": comp["2024_D_GE4"], "2024_FAT": comp["2024_FAT"],
                    "2014_D_GE4": comp["2014_D_GE4"], "2014_FAT": comp["2014_FAT"]},
        "figure3": {"paired_2024": paired["2024"], "paired_2014": paired["2014"]},
        "figure4": {"industry_D_GE4_2024": ind_dge4["2024"], "industry_D_GE4_2014": ind_dge4["2014"]},
        "figure5": {"industry_FAT_2024": ind_fat_24, "industry_FAT_2014": ind_fat_14,
                    "industry_paired_2024": {k: ind_pair[k] for k in FAT_IND_2024}},
    }

    # ---------------- 汇总 JSON ----------------
    res = {
        "meta": {
            "round": "round-012 candidate 1", "dataset": "Eurostat hsw_n2_07 (NR, 2014 and 2024)",
            "panel_rows": len(rows), "seed": SEED, "bootstrap_B": B, "permutation_BP": BP,
            "main_denominator": "s12", "main_threshold": "UNK/TOTAL <= 0.20",
            "purpose": "stage 2 main analysis: industry x injury-type composition and severity gradient",
            "generated_by": "阶段2-Eurostat伤害类型行业/analysis.py",
        },
        "sample_flow": flow,
        "composition_2024": {"D_GE4": comp["2024_D_GE4"], "FAT": comp["2024_FAT"]},
        "composition_2014": {"D_GE4": comp["2014_D_GE4"], "FAT": comp["2014_FAT"]},
        "paired_fat_minus_ge4": {"2024": paired["2024"], "2014": paired["2014"]},
        "paired_threshold_subsets": thr_subsets,
        "change_2014_2024": {"D_GE4": ch_g, "FAT": ch_f},
        "industry_D_GE4": {"2024": ind_dge4["2024"], "2014": ind_dge4["2014"]},
        "industry_FAT": {"2024": ind_fat_24, "2014": ind_fat_14, "n_countries_by_industry_2024": fat_ind_n},
        "industry_paired_fat_minus_ge4_2024": ind_pair,
        "dispersion": dispersion,
        "wilson_2024_fat_country": wilson_fat_country,
        "wilson_2024_fat_summary": wilson_fat_summary,
        "sensitivity": sens,
        "figures_source": fig_src,
        "assertions": {"n_checks": len(A.get("checks", [])), "violations": A["violations"],
                       "checks": A.get("checks", [])},
    }
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)

    # ---------------- Markdown 结果 ----------------
    md = build_md(res)
    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write(md)

    print("checks:", len(A.get("checks", [])), "violations:", len(A["violations"]))
    if A["violations"]:
        for v in A["violations"]:
            print("VIOLATION:", v)
    print("wrote", OUT_JSON.name, OUT_MD.name)


def build_md(res):
    L = []
    L.append("# 阶段 2 · 结果：Eurostat ESAW 行业×伤害类型构成与严重度梯度（round-012 候选 1）")
    L.append("")
    L.append("> 2026-12-25 ｜ 数据：Eurostat `hsw_n2_07`（2014 与 2024，31 国，21 个 NACE 一级大类）｜ 面板：`injury_industry_panel.csv`（1364 行 × 61 列）｜ 脚本：`analysis.py` ｜ 种子 20261225，国家整群 bootstrap B=2000，符号翻转置换 20000 次 ｜ 主分母 12 类已指明伤害合计 `s12`，主样本 `UNK/TOTAL <= 0.20`")
    L.append("")
    L.append("## 1. 样本流与报告完整度（表 1，图 1 源数据）")
    L.append("")
    L.append("面格局 1364 行（31 国 × 2 年 × 22 个 NACE 代码），国家年 TOTAL 行 62 条，2014 年 31 国有数据，2024 年 UK 无数据 22 行，2024 年 30 国有数据。")
    L.append("")
    L.append("| 年-严重度 | 有 TOTAL > 0 | valid | main（UNK <= 20%） | 阈值 10% | 阈值 5% | FAT 计数 >= 20 | FAT 计数 >= 10 | valid 排除国家 | 全部排除国家 |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    order = ["2014_D_GE4", "2014_FAT", "2024_D_GE4", "2024_FAT"]
    def dk(k):
        return k.replace("_D_GE4", " D_GE4").replace("_FAT", " FAT")
    for k in order:
        v = res["sample_flow"]["by_year_sev"][k]
        L.append("| %s | %d | %d | %d | %d | %d | %d | %d | %s | %s |" % (
            dk(k), v["has_total"], v["valid"], v["main"], v["thr10"], v["thr5"],
            v["fat_ge20"], v["fat_ge10"],
            ", ".join(v["excluded_from_valid"]) if v["excluded_from_valid"] else "无",
            ", ".join(v["excluded_from_has"]) if v["excluded_from_has"] else "无"))
    L.append("")
    L.append("- 2024 年 FAT 中 IE 总数 29 起全部 UNK、LU 总数 4 起全部 OTH，两国有数据但 12 类合计为 0，属无效国年。")
    L.append("- 2014 年 b 旗标五国 BE、EL、FR、NL、NO 覆盖全部行业与伤害类型单元格，2024 年国家层无旗标。")
    L.append("- UNK 份额（valid 国家年）：")
    L.append("")
    L.append("| 年-严重度 | n | 中位 | Q1 | Q3 | 最大（国家） | >10% 国家数 | >20% 国家数 |")
    L.append("|---|---|---|---|---|---|---|---|")
    for k in order:
        u = res["sample_flow"]["by_year_sev"][k]["unk"]
        L.append("| %s | %d | %s | %s | %s | %s (%s) | %d | %d |" % (
            dk(k), u["n"], pct(u["median"]), pct(u["q1"]), pct(u["q3"]),
            pct(u["max"]), u["max_geo"], u["n_gt10"], u["n_gt20"]))
    L.append("")
    u24f = res["sample_flow"]["by_year_sev"]["2024_FAT"]["unk"]
    L.append("- 2024 年 FAT 的 UNK 超过 10%% 的 valid 国家为 %s，系统性高于 D_GE4（2024 年 D_GE4 该名单为 %s）。" % (
        ", ".join(u24f["countries_gt10"]), ", ".join(res["sample_flow"]["by_year_sev"]["2024_D_GE4"]["unk"]["countries_gt10"])))
    L.append("")

    # 表 2
    L.append("## 2. 国家层面 12 类伤害类型构成（表 2，图 2 源数据）")
    L.append("")
    for year in ("2024", "2014"):
        for sev in SEVS:
            cs = res["composition_%s" % year][sev]
            L.append("### 表 2 %s 年 %s 主样本（n = %d 国，12 类合计分母）" % (year, sev, cs["n_country_years"]))
            L.append("")
            L.append("| 类别 | n | 中位 | Q1 | Q3 | 最小（国家） | 最大（国家） | bootstrap 95% CI |")
            L.append("|---|---|---|---|---|---|---|---|")
            for c in cs["ranked"]:
                g = cs[c]
                L.append("| %s | %d | %s | %s | %s | %s (%s) | %s (%s) | %s |" % (
                    c, g["n"], pct(g["median"]), pct(g["q1"]), pct(g["q3"]),
                    pct(g["min"]), g["min_geo"], pct(g["max"]), g["max_geo"], ci_txt(g.get("ci95"))))
            L.append("")
    L.append("- 2024 年 D_GE4 前三位为 INJ010 41.81%、INJ030 25.40%、INJ020 18.16%，2024 年 FAT 前三位为 INJ120 45.13%、INJ050 24.68%、INJ020 6.45%。")
    L.append("- 2014 年 D_GE4 与 FAT 的前三位分别为 INJ010、INJ030、INJ020 与 INJ120、INJ050、INJ080。")
    L.append("")

    # 表 3
    L.append("## 3. 同国同年 FAT 减 D_GE4 配对差（表 3，图 3 源数据，P1 至 P3）")
    L.append("")
    for year in ("2024", "2014"):
        ps = res["paired_fat_minus_ge4"][year]
        L.append("### 表 3 %s 年主样本同国配对 FAT 减 D_GE4（n = %d 对）" % (year, ps["n_pairs"]))
        L.append("")
        L.append("| 类别 | n | 中位差 | Q1 | Q3 | 正/负/零 | 最小（国家） | 最大（国家） | bootstrap 95% CI | Wilcoxon p | BH q |")
        L.append("|---|---|---|---|---|---|---|---|---|---|---|")
        for c in ps["ranked_by_median"]:
            g = ps[c]
            L.append("| %s | %d | %s | %s | %s | %d/%d/%d | %s (%s) | %s (%s) | %s | %s | %s |" % (
                c, g["n"], pp(g["median"]), pp(g["q1"]), pp(g["q3"]), g["n_pos"], g["n_neg"], g["n_zero"],
                pp(g["min"]), g["min_geo"], pp(g["max"]), g["max_geo"], ci_txt(g.get("ci95"), as_pct=False),
                fp(g["wilcoxon"]["p_two_sided"]), fq(g.get("q_wilcoxon_bh"))))
        L.append("")
    L.append("- 预指定 P1（INJ120 多处损伤）2024 年配对差中位 +44.75 个百分点（17 正 1 负 2 持平），P2（INJ050 脑震荡与内部损伤）+19.96 个百分点（18 正 2 负），P3（INJ010 伤口与浅表损伤）-38.73 个百分点（1 正 19 负）。")
    L.append("- 2014 年 25 对方向一致：INJ120 +38.34、INJ050 +24.70、INJ010 -38.05 个百分点。")
    L.append("- FAT 计数门槛子集：2024 年 TOTAL >= 20 的 15 对与 2014 年 21 对结果见第 8 节表 8 与 JSON。")
    L.append("")

    # 表 4
    L.append("## 4. 2014 至 2024 全国层同国配对变化（表 4）")
    L.append("")
    for sev in SEVS:
        ch = res["change_2014_2024"][sev]
        L.append("### 表 4 %s 同国配对变化 2024 减 2014（n = %d 对）" % (sev, ch["n_pairs"]))
        L.append("")
        L.append("| 类别 | n | 中位变化 | Q1 | Q3 | 升/降/零 | bootstrap 95% CI | Wilcoxon p | BH q |")
        L.append("|---|---|---|---|---|---|---|---|---|")
        for c in ch["ranked_by_median"]:
            g = ch[c]
            L.append("| %s | %d | %s | %s | %s | %d/%d/%d | %s | %s | %s |" % (
                c, g["n"], pp(g["median"]), pp(g["q1"]), pp(g["q3"]), g["n_up"], g["n_down"], g["n_zero"],
                ci_txt(g.get("ci95"), as_pct=False), fp(g["wilcoxon"]["p_two_sided"]), fq(g.get("q_wilcoxon_bh"))))
        L.append("")
    L.append("- 国家集合：D_GE4 共同 27 国（2014 主样本剔除的 SE 未纳入），FAT 共同 19 国。")
    L.append("- D_GE4 INJ010 中位 +2.06 个百分点（17 升 10 降），FAT INJ120 +5.97 个百分点（12 升 4 降），FAT INJ050 -3.18 个百分点（8 升 11 降）。")
    L.append("")

    # 表 5
    L.append("## 5. 行业层 D_GE4 构成谱（表 5，图 4 源数据）")
    L.append("")
    for year in ("2024", "2014"):
        cs = res["industry_D_GE4"][year]
        inds = sorted(cs.keys())
        L.append("### 表 5%s %s 年 21 个行业 D_GE4 中位份额（行级 main，分母 12 类合计）" % ("A" if year == "2024" else "B", year))
        L.append("")
        L.append("| 行业 | n | " + " | ".join(CATS) + " |")
        L.append("|---" * (2 + len(CATS)) + "|")
        for ind in inds:
            vals = " | ".join(pct(cs[ind]["cats"][c]["median"]) for c in CATS)
            L.append("| %s | %d | %s |" % (ind, cs[ind]["n"], vals))
        L.append("")
    L.append("### 表 5C 2024 年行业首位与前两位差")
    L.append("")
    L.append("| 行业 | n | 首位 | 前两位 | 首位中位 | 第二位中位 | 差（百分点） | 并列前两位 |")
    L.append("|---|---|---|---|---|---|---|---|")
    for ind in sorted(res["industry_D_GE4"]["2024"].keys()):
        g = res["industry_D_GE4"]["2024"][ind]
        L.append("| %s | %d | %s | %s | %s | %s | %s | %s |" % (
            ind, g["n"], g["top1"], g["top2"], pct(g["top1_median"]), pct(g["top2_median"]),
            ("%.2f" % (g["top_gap"] * 100.0)) if g["top_gap"] is not None else "-",
            "是" if g["tie_top_two"] else "否"))
    L.append("")
    tie_s = [ind for ind in sorted(res["industry_D_GE4"]["2024"].keys()) if res["industry_D_GE4"]["2024"][ind]["tie_top_two"]]
    L.append("- 2024 年 D_GE4 行业首位：INJ010 领先 16 个行业，INJ030 领先 5 个行业，其中 %s 两首位差小于 5 个百分点，按并列前两位报告。" % "、".join(tie_s))
    L.append("")

    # 表 6
    L.append("## 6. 行业层 FAT 构成谱与行业配对差（表 6，图 5 源数据，P4 与 P5）")
    L.append("")
    L.append("### 表 6A 2024 年 11 个达标行业 FAT 中位份额（行级 main，n >= 10 国，含各行业国家数与计数）")
    L.append("")
    L.append("| 行业 | n | 中位计数 | <10 起国家 | <20 起国家 | " + " | ".join(CATS) + " |")
    L.append("|---" * (5 + len(CATS)) + "|")
    cs6 = res["industry_FAT"]["2024"]
    for ind in FAT_IND_2024:
        g = cs6[ind]
        vals = " | ".join(pct(g["cats"][c]["median"]) for c in CATS)
        L.append("| %s | %d | %s | %d | %d | %s |" % (
            ind, g["n"], ("%.1f" % g["count_median"]) if g["count_median"] is not None else "-",
            g["lt10"], g["lt20"], vals))
    L.append("")
    L.append("### 表 6B 2024 年 11 个达标行业同国 FAT 减 D_GE4 配对差（P4 为 INJ010，P5 为 INJ120）")
    L.append("")
    L.append("| 行业 | n 对 | INJ010 中位差 | CI | 正/负 | Wilcoxon p | BH q | INJ120 中位差 | CI | 正/负 | Wilcoxon p | BH q |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for ind in FAT_IND_2024:
        g = res["industry_paired_fat_minus_ge4_2024"][ind]
        a, b = g["INJ010"], g["INJ120"]
        L.append("| %s | %d | %s | %s | %d/%d | %s | %s | %s | %s | %d/%d | %s | %s |" % (
            ind, g["n_pairs"], pp(a["median"]), ci_txt(a.get("ci95"), as_pct=False), a["n_pos"], a["n_neg"],
            fp(a["wilcoxon"]["p_two_sided"]), fq(a.get("q_industry_bh")),
            pp(b["median"]), ci_txt(b.get("ci95"), as_pct=False), b["n_pos"], b["n_neg"],
            fp(b["wilcoxon"]["p_two_sided"]), fq(b.get("q_industry_bh"))))
    L.append("")
    L.append("- 2024 年行业层 FAT 中位计数最高为 F 13.5 起、H 9 起、C 7 起，多数行业中位 1 至 4 起，小计数风险大，表 6A 与表 6B 的行业层 FAT 结果只作描述并附 Wilson 区间与计数门槛敏感性。")
    L.append("- 2024 年 11 个达标行业以外 10 个 FAT 行业国家数不足 10，只进 JSON 与后续补充表。")
    L.append("")

    # 表 7
    L.append("## 7. 国家间离散度与 UNK 分布（表 7）")
    L.append("")
    for key in ("2024_D_GE4", "2024_FAT", "2014_D_GE4", "2014_FAT"):
        dd = res["dispersion"][key]
        L.append("### 表 7 %s 国家间离散度（主样本）" % dk(key))
        L.append("")
        L.append("| 类别 | n | 中位 | Q1 | Q3 | IQR（百分点） | 最小（国家） | 最大（国家） | 极差（百分点） |")
        L.append("|---|---|---|---|---|---|---|---|---|")
        for c in CATS:
            g = dd[c]
            L.append("| %s | %d | %s | %s | %s | %s | %s (%s) | %s (%s) | %s |" % (
                c, g["n"], pct(g["median"]), pct(g["q1"]), pct(g["q3"]),
                ("%.2f" % (g["iqr_pp"] * 100.0)) if g["iqr_pp"] is not None else "-",
                pct(g["min"]), g["min_geo"], pct(g["max"]), g["max_geo"],
                ("%.2f" % (g["range_pp"] * 100.0)) if g["range_pp"] is not None else "-"))
        L.append("")
    L.append("### 表 7E 2024 年 FAT 主样本（20 国）国家层 Wilson 95% 区间中位数")
    L.append("")
    L.append("| 类别 | 区间下界中位 | 区间上界中位 | n 国 |")
    L.append("|---|---|---|---|")
    for c in CATS:
        w = res["wilson_2024_fat_summary"][c]
        L.append("| %s | %s | %s | %d |" % (c, pct(w["lo_median"]), pct(w["hi_median"]), w["n"]))
    L.append("")

    # 表 8
    L.append("## 8. 敏感性分析汇总（表 8）")
    L.append("")
    S = res["sensitivity"]
    L.append("### 8.1 分母替换 s13 与 TOTAL")
    L.append("")
    L.append("| 年-严重度 | 分母 | INJ010 | INJ030 | INJ050 | INJ120 |")
    L.append("|---|---|---|---|---|---|")
    for y in ("2024", "2014"):
        for sev in SEVS:
            k = "%s_%s" % (y, sev)
            rec = S["denominator"]["composition_key_medians"][k]
            for den in ("s13", "total"):
                m = rec[den + "_key_medians"]
                L.append("| %s %s | %s | %s | %s | %s | %s |" % (
                    y, sev, den, pct(m["INJ010"]), pct(m["INJ030"]), pct(m["INJ050"]), pct(m["INJ120"])))
    L.append("")
    L.append("配对差（FAT 减 D_GE4）在 s12、s13 与 TOTAL 分母下的中位：")
    L.append("")
    L.append("| 年份 | 分母 | INJ120（P1） | INJ050（P2） | INJ010（P3） |")
    L.append("|---|---|---|---|---|")
    for y in ("2024", "2014"):
        L.append("| %s | s12 | %s | %s | %s |" % (
            y, pp(res["paired_fat_minus_ge4"][y]["INJ120"]["median"]),
            pp(res["paired_fat_minus_ge4"][y]["INJ050"]["median"]),
            pp(res["paired_fat_minus_ge4"][y]["INJ010"]["median"])))
        for den in ("s13", "total"):
            rec = S["denominator"]["paired_key"][y][den]
            L.append("| %s | %s | %s | %s | %s |" % (
                y, den, pp(rec["INJ120"]["median"]), pp(rec["INJ050"]["median"]), pp(rec["INJ010"]["median"])))
    L.append("")
    L.append("### 8.2 UNK 阈值 10% 与 5%")
    L.append("")
    L.append("| 年-阈值 | n D_GE4 | n FAT | INJ010 中位 D_GE4 | INJ120 中位 FAT | P1 INJ120 配对差 | P2 INJ050 | P3 INJ010 |")
    L.append("|---|---|---|---|---|---|---|---|")
    for y in ("2024", "2014"):
        for thr in ("thr10", "thr05"):
            k = "%s_%s" % (y, thr)
            u = S["unk_threshold"][k]
            ppd = u["paired_fat_minus_ge4"]
            L.append("| %s %s | %d | %d | %s | %s | %s | %s | %s |" % (
                y, thr.replace("thr", ""), u["n_ge4"], u["n_fat"],
                pct(u["ge4_medians"]["INJ010"]), pct(u["fat_medians"]["INJ120"]),
                pp(ppd["INJ120"]["median"]), pp(ppd["INJ050"]["median"]), pp(ppd["INJ010"]["median"])))
    L.append("")
    L.append("### 8.3 FAT 计数门槛 TOTAL >= 20 与 >= 10（国家层）")
    L.append("")
    L.append("| 年-门槛 | n FAT | INJ120 中位 | INJ050 中位 | INJ010 中位 | P1 INJ120 配对差 | P2 INJ050 | P3 INJ010 | n 对 |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for y in ("2024", "2014"):
        for thr in ("ge20", "ge10"):
            k = "%s_%s" % (y, thr)
            u = S["fat_count_threshold"][k]
            ppd = u["paired"]
            L.append("| %s %s | %d | %s | %s | %s | %s | %s | %s | %d |" % (
                y, thr, u["n_fat"], pct(u["fat_medians"]["INJ120"]), pct(u["fat_medians"]["INJ050"]),
                pct(u["fat_medians"]["INJ010"]),
                pp(ppd["INJ120"]["median"]), pp(ppd["INJ050"]["median"]), pp(ppd["INJ010"]["median"]),
                ppd["INJ120"]["n"]))
    L.append("")
    L.append("### 8.4 2014 年 b 旗标五国剔除")
    L.append("")
    b = S["b_flag_2014_exclusion"]
    L.append("- 2014 年剔除 b 旗标五国后：D_GE4 n = %d，INJ010 中位 %s，INJ050 中位 %s，FAT n = %d，INJ120 中位 %s，INJ050 中位 %s。" % (
        b["D_GE4_2014_excl_b"]["n"], pct(b["D_GE4_2014_excl_b"]["medians"]["INJ010"]),
        pct(b["D_GE4_2014_excl_b"]["medians"]["INJ050"]),
        b["FAT_2014_excl_b"]["n"], pct(b["FAT_2014_excl_b"]["medians"]["INJ120"]),
        pct(b["FAT_2014_excl_b"]["medians"]["INJ050"])))
    for y in (2014, 2024):
        rec = b["paired_%d_excl_b" % y]
        L.append("- %d 年配对差剔除 b 旗标国家后 n = %d 对：INJ120 %s，INJ050 %s，INJ010 %s。" % (
            y, rec["n_pairs"], pp(rec["INJ120"]["median"]), pp(rec["INJ050"]["median"]), pp(rec["INJ010"]["median"])))
    for sev in SEVS:
        rec = b["change_%s_excl_b" % sev]
        bc = rec["by_cat"]
        L.append("- 2014 至 2024 %s 配对变化剔除 b 旗标国家后 n = %d 对：INJ010 %s，INJ050 %s，INJ120 %s。" % (
            sev, rec["n_pairs"], pp(bc["INJ010"]["median"]), pp(bc["INJ050"]["median"]), pp(bc["INJ120"]["median"])))
    L.append("")
    L.append("### 8.5 固定共同国家面板与 8.6 留一国家")
    L.append("")
    F = S["fixed_common_panel"]
    for sev in SEVS:
        L.append("- %s 共同国家 %d 国（2014 主样本 %d，2024 主样本 %d），2024 构成中位：INJ010 %s，INJ050 %s，INJ120 %s（全主样本为 %s，%s，%s）。" % (
            sev, F[sev]["n_common"], F[sev]["n_2014"], F[sev]["n_2024"],
            pct(F[sev]["medians_2024"]["INJ010"]), pct(F[sev]["medians_2024"]["INJ050"]),
            pct(F[sev]["medians_2024"]["INJ120"]),
            pct(F[sev]["full_main_medians_2024"]["INJ010"]), pct(F[sev]["full_main_medians_2024"]["INJ050"]),
            pct(F[sev]["full_main_medians_2024"]["INJ120"])))
    loo = S["leave_one_country"]
    for y in ("paired_2024", "paired_2014"):
        for c in KEY3:
            r = loo[y][c]
            L.append("- 留一国家 %s %s：剔除单国后中位差范围 %s 至 %s（最低为剔除 %s，最高为剔除 %s）。" % (
                y, c, pp(r["range"][0]), pp(r["range"][1]), r["drop_min"][0], r["drop_max"][0]))
    for sev in SEVS:
        for c in KEY5:
            r = loo["change_" + sev][c]
            L.append("- 留一国家 配对变化 %s %s：范围 %s 至 %s。" % (sev, c, pp(r["range"][0]), pp(r["range"][1])))
    L.append("")
    L.append("### 8.7 行业层口径对照、8.8 两年合并谱、8.9 计数加权、8.10 EU27 基准、8.11 首位规则、8.12 剔除 DE IS IT")
    L.append("")
    fc = S["industry_filter_compare"]
    for sev in SEVS:
        L.append("- 行业层筛选对照 %s：行级 main 与国家年 cy_main 两种口径的 INJ010 最大绝对差 %s，INJ120 最大绝对差 %s，首位变化行业 %s。" % (
            sev, pct(fc[sev]["max_abs_diff_INJ010"]), pct(fc[sev]["max_abs_diff_INJ120"]),
            ", ".join(fc[sev]["top1_changed"]) if fc[sev]["top1_changed"] else "无"))
    pf = S["industry_fat_pooled_2014_2024"]
    L.append("- 行业层 FAT 两年合并谱（11 达标行业）：首位 INJ120 为 %d 个行业，INJ050 为 %d 个行业，INJ120 合并份额范围 %s 至 %s。" % (
        sum(1 for ind in FAT_IND_2024 if pf[ind]["top1"] == "INJ120"),
        sum(1 for ind in FAT_IND_2024 if pf[ind]["top1"] == "INJ050"),
        pct(min(pf[ind]["INJ120"] for ind in FAT_IND_2024)),
        pct(max(pf[ind]["INJ120"] for ind in FAT_IND_2024))))
    cw = S["count_weighted"]
    for y in ("paired_2024", "paired_2014"):
        L.append("- 计数加权 %s：P1 INJ120 加权均值 %s（CI %s），等权中位 %s，P2 INJ050 加权 %s（CI %s），P3 INJ010 加权 %s（CI %s）。" % (
            y, pp(cw[y]["INJ120"]["weighted_mean"]), ci_txt(cw[y]["INJ120"]["weighted_ci95"], as_pct=False),
            pp(cw[y]["INJ120"]["equal_weight_median"]),
            pp(cw[y]["INJ050"]["weighted_mean"]), ci_txt(cw[y]["INJ050"]["weighted_ci95"], as_pct=False),
            pp(cw[y]["INJ010"]["weighted_mean"]), ci_txt(cw[y]["INJ010"]["weighted_ci95"], as_pct=False)))
    for sev in SEVS:
        L.append("- 计数加权配对变化 %s：INJ010 %s（CI %s），INJ050 %s（CI %s），INJ120 %s（CI %s）。" % (
            sev, pp(cw["change_" + sev]["INJ010"]["weighted_mean"]),
            ci_txt(cw["change_" + sev]["INJ010"]["weighted_ci95"], as_pct=False),
            pp(cw["change_" + sev]["INJ050"]["weighted_mean"]),
            ci_txt(cw["change_" + sev]["INJ050"]["weighted_ci95"], as_pct=False),
            pp(cw["change_" + sev]["INJ120"]["weighted_mean"]),
            ci_txt(cw["change_" + sev]["INJ120"]["weighted_ci95"], as_pct=False)))
    eu = S["eu27_benchmark"]
    for y in ("2024", "2014"):
        for sev in SEVS:
            k = "%s_%s" % (y, sev)
            L.append("- EU27_2020 同分母基准 %s：s12 份额 INJ010 %s，INJ030 %s，INJ050 %s，INJ120 %s，主样本中位与基准差（百分点）INJ010 %s，INJ050 %s，INJ120 %s。" % (
                k, pct(eu[k]["eu27_share_s12"]["INJ010"]), pct(eu[k]["eu27_share_s12"]["INJ030"]),
                pct(eu[k]["eu27_share_s12"]["INJ050"]), pct(eu[k]["eu27_share_s12"]["INJ120"]),
                ("%.2f" % eu[k]["diff_main_minus_eu27_pp"]["INJ010"]) if eu[k]["diff_main_minus_eu27_pp"]["INJ010"] is not None else "-",
                ("%.2f" % eu[k]["diff_main_minus_eu27_pp"]["INJ050"]) if eu[k]["diff_main_minus_eu27_pp"]["INJ050"] is not None else "-",
                ("%.2f" % eu[k]["diff_main_minus_eu27_pp"]["INJ120"]) if eu[k]["diff_main_minus_eu27_pp"]["INJ120"] is not None else "-"))
    ts = S["leading_type_allvalid_sensitivity"]
    for sev in SEVS:
        L.append("- 首位并列规则敏感性 %s：全有效样本首位变化行业 %s，主样本并列前两位行业 %s，全有效样本并列前两位行业 %s。" % (
            sev, ", ".join(ts[sev]["top1_changed"]) if ts[sev]["top1_changed"] else "无",
            ", ".join(ts[sev]["tie_main"]) if ts[sev]["tie_main"] else "无",
            ", ".join(ts[sev]["tie_valid"]) if ts[sev]["tie_valid"] else "无"))
    ex = S["exclude_DE_IS_IT"]
    L.append("- 剔除 DE、IS、IT 后 2024 年：D_GE4 n = %d，INJ010 中位 %s，INJ050 %s，INJ120 %s，FAT n = %d，INJ120 中位 %s，配对 n = %d，INJ120 %s，INJ050 %s，INJ010 %s。" % (
        ex["comp_D_GE4"]["n"], pct(ex["comp_D_GE4"]["medians"]["INJ010"]), pct(ex["comp_D_GE4"]["medians"]["INJ050"]),
        pct(ex["comp_D_GE4"]["medians"]["INJ120"]), ex["comp_FAT"]["n"], pct(ex["comp_FAT"]["medians"]["INJ120"]),
        ex["paired_2024"]["n_pairs"], pp(ex["paired_2024"]["by_cat"]["INJ120"]["median"]),
        pp(ex["paired_2024"]["by_cat"]["INJ050"]["median"]), pp(ex["paired_2024"]["by_cat"]["INJ010"]["median"])))
    L.append("")
    L.append("## 9. 图 1 至图 5 源数据与交付说明")
    L.append("")
    L.append("- 图 1 样本流：`results_stage2.json` 的 `figures_source.figure1` 与 `sample_flow`（1364 行到四个年-严重度的 has、valid、main、阈值 10% 与 5%、FAT 计数门槛国家数）。")
    L.append("- 图 2 2024 年国家层面构成：`figures_source.figure2` 与 `composition_2024`（12 类中位、IQR、bootstrap CI、国家极值）。")
    L.append("- 图 3 同国 FAT 减 D_GE4 配对差：`figures_source.figure3` 与 `paired_fat_minus_ge4`（2024 与 2014，12 类中位差、IQR、CI、正负对数）。")
    L.append("- 图 4 行业层 D_GE4 构成谱：`figures_source.figure4` 与 `industry_D_GE4`（2024 与 2014 共 21 个行业 12 类中位份额、首位与前两位差）。")
    L.append("- 图 5 行业层 FAT 构成与行业配对差：`figures_source.figure5` 与 `industry_FAT` 与 `industry_paired_fat_minus_ge4_2024`（11 个达标行业）。")
    L.append("- 所有表 1 至表 8 与图 1 至图 5 的数值均可在 `results_stage2.json` 的对应键下回查，断言 %d 项，失败 %d 项。" % (
        res["assertions"]["n_checks"], len(res["assertions"]["violations"])))
    L.append("")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
