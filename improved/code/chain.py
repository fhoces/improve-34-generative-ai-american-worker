"""Share of workers in occupations with at least a given share of tasks exposed to GPT-4 (beta measure).

Steps: read the occupation exposure file, collapse O*NET-SOC codes to SOC 2018 detailed codes, attach to OEWS detailed
employment, weight by employment, divide by the chosen denominator. Every open choice is read from settings.json.
"""
import json
import os
import sys

import pandas as pd


def load_settings(path=None):
    path = path or os.path.join(os.path.dirname(os.path.abspath(__file__)), "settings.json")
    with open(path) as f:
        return {k: v for k, v in json.load(f).items() if not k.startswith("_")}


def read_exposure(path, s):
    o = pd.read_csv(path, dtype={"O*NET-SOC Code": str})
    col = f"{s['rater']}_rating_{s['statistic']}"
    if col not in o.columns:
        sys.exit(f"stop: column {col} not in {os.path.basename(path)}")
    o = o[["O*NET-SOC Code", col]].rename(columns={"O*NET-SOC Code": "onet", col: "exposure"})
    o["soc"] = o["onet"].str[:7]
    return o


def read_oews(path, s):
    d = pd.read_excel(path, dtype=str)
    total = float(d.loc[d["OCC_CODE"] == "00-0000", "TOT_EMP"].iloc[0])
    x = d[d["O_GROUP"] == s["oews_group"]][["OCC_CODE", "OCC_TITLE", "TOT_EMP"]].copy()
    x["emp"] = pd.to_numeric(x["TOT_EMP"], errors="coerce")
    return x.drop(columns="TOT_EMP").rename(columns={"OCC_CODE": "soc"}), total


def soc_exposure(o, s):
    agg = "max" if s["soc_pool"] == "max" else "mean"
    return o.groupby("soc")["exposure"].agg(agg)


def attach(oews, o, s):
    by_soc = soc_exposure(o, s)
    out = oews.copy()
    out["exposure"] = out["soc"].map(by_soc)
    out["how"] = out["exposure"].notna().map({True: "exact", False: ""})
    if s["broad_fallback"]:
        o6 = o.assign(soc6=o["soc"].str[:6])
        agg = "max" if s["soc_pool"] == "max" else "mean"
        by6 = o6.groupby("soc6")["exposure"].agg(agg)
        need = out["exposure"].isna() & out["soc"].str.endswith("0")
        out.loc[need, "exposure"] = out.loc[need, "soc"].str[:6].map(by6)
        out.loc[need & out["exposure"].notna(), "how"] = "broad pool"
    out["how"] = out["how"].replace("", "unmatched")
    return out


def exposed(e, threshold, s):
    if s["comparison"] == ">=":
        return e >= threshold - s["tolerance"]
    return e > threshold + s["tolerance"]


def share(table, total, threshold, s, weight=True):
    m = table[table["exposure"].notna() & table["emp"].notna()]
    w = m["emp"] if weight else pd.Series(1.0, index=m.index)
    hit = exposed(m["exposure"], threshold, s)
    if not weight:
        return 100.0 * hit.sum() / len(m)
    denom = total if s["denominator"] == "total_row" else float(m["emp"].sum())
    return 100.0 * float(w[hit].sum()) / denom


def run(exposure_path, oews_path, s):
    o = read_exposure(exposure_path, s)
    oews, total = read_oews(oews_path, s)
    t = attach(oews, o, s)
    return t, total, {
        "main": share(t, total, s["threshold_main"], s),
        "side": share(t, total, s["threshold_side"], s),
    }
