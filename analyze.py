"""Distribution + counts analysis for us-tx.json and tw.json.

Produces:
  charts/<region>_<field>.png  — one PNG per (region, field)
  report.md                    — human-readable summary
  summary.json                 — machine-readable counts + stats
"""
from __future__ import annotations

import json
import os
import re
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

# CJK font fallback so Taiwan city names render
plt.rcParams["font.sans-serif"] = [
    "Arial Unicode MS", "Heiti TC", "Hiragino Sans GB", "PingFang TC",
    "Songti SC", "DejaVu Sans",
]
plt.rcParams["axes.unicode_minus"] = False
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path("/Users/saishshinde/Desktop/Data Analysis")
CHARTS = ROOT / "charts"
CHARTS.mkdir(exist_ok=True)

FILES = {
    "us-tx": ROOT / "us-tx.json",
    "tw": ROOT / "tw.json",
}

# --- helpers ----------------------------------------------------------------

TX_CITY_RE = re.compile(r",\s*([A-Za-z .'\-]+?),\s*TX(?:\s+\d{5})?\s*$")


def parse_city(addr: str | None, region: str) -> str | None:
    """Pull a 'city' token out of the free-form address string."""
    if not addr:
        return None
    addr = addr.strip()
    if region == "us-tx":
        m = TX_CITY_RE.search(addr)
        if m:
            return m.group(1).strip().title()
        # fallback: token before ", TX"
        if ", TX" in addr:
            left = addr.split(", TX")[0]
            return left.split(",")[-1].strip().title() or None
        return None
    # tw — addresses are "<place>, <city>, <postcode>" with CJK city names
    parts = [p.strip() for p in addr.split(",") if p.strip()]
    for p in parts:
        # city tokens end with 市 (city) or 縣 (county)
        if p.endswith("市") or p.endswith("縣"):
            return p
    # fallback: 2nd-to-last part
    if len(parts) >= 2:
        return parts[-2]
    return None


def category_top(cat: str | None) -> str:
    """Top-level OSM category (text before '=')."""
    if not cat:
        return "unknown"
    return cat.split("=", 1)[0]


def fmt(n: float) -> str:
    return f"{n:,.4f}" if abs(n) < 1000 else f"{n:,.2f}"


def skew_label(skew: float) -> str:
    if abs(skew) < 0.5:
        return "approximately symmetric"
    if skew > 0:
        return "right-skewed (positive)" if skew < 1 else "highly right-skewed"
    return "left-skewed (negative)" if skew > -1 else "highly left-skewed"


# --- per-region analysis ----------------------------------------------------

summary: dict = {}
report_lines: list[str] = []

report_lines.append("# Distribution & Counts Report\n")
report_lines.append(
    "Source files: `us-tx.json` (Texas POIs) and `tw.json` (Taiwan POIs).  \n"
    "Schema per record: `name, name_alt, address, lat, lon, category, seasonality`.\n"
)

for region, path in FILES.items():
    with open(path) as fp:
        records = json.load(fp)
    df = pd.DataFrame(records)
    n = len(df)

    # derive helper columns
    df["category_top"] = df["category"].map(category_top)
    df["city"] = df["address"].apply(lambda a: parse_city(a, region))

    # numeric stats for lat / lon
    numeric_stats = {}
    for col in ("lat", "lon"):
        s = pd.to_numeric(df[col], errors="coerce").dropna()
        # subsample for normaltest because scipy caps at huge n with same answer
        sample = s.sample(min(len(s), 5000), random_state=0)
        try:
            k2, p = stats.normaltest(sample)
        except Exception:
            k2, p = float("nan"), float("nan")
        numeric_stats[col] = {
            "count": int(s.size),
            "mean": float(s.mean()),
            "std": float(s.std()),
            "min": float(s.min()),
            "p25": float(s.quantile(0.25)),
            "median": float(s.median()),
            "p75": float(s.quantile(0.75)),
            "max": float(s.max()),
            "skew": float(s.skew()),
            "kurtosis": float(s.kurtosis()),
            "normaltest_p": float(p),
            "is_normal_5pct": bool(p > 0.05),
        }

    # categorical counts
    cat_counts = df["category"].value_counts()
    cat_top_counts = df["category_top"].value_counts()
    season_counts = df["seasonality"].value_counts(dropna=False)
    city_counts = df["city"].value_counts(dropna=True)

    summary[region] = {
        "total_records": n,
        "missing_per_field": {c: int(df[c].isna().sum()) for c in df.columns},
        "numeric_stats": numeric_stats,
        "category_unique": int(df["category"].nunique()),
        "category_top10": cat_counts.head(10).to_dict(),
        "category_top_unique": int(df["category_top"].nunique()),
        "category_top_counts": cat_top_counts.to_dict(),
        "seasonality_counts": season_counts.to_dict(),
        "city_unique": int(df["city"].nunique()),
        "city_top15": city_counts.head(15).to_dict(),
    }

    # ---- charts -----------------------------------------------------------
    # 1) lat & lon histograms with normal overlay
    for col in ("lat", "lon"):
        s = pd.to_numeric(df[col], errors="coerce").dropna()
        fig, ax = plt.subplots(figsize=(9, 5))
        n_bins = 60
        counts, bins, _ = ax.hist(
            s, bins=n_bins, density=True, alpha=0.65, color="#3b82f6", edgecolor="white"
        )
        # normal pdf overlay
        mu, sigma = s.mean(), s.std()
        x = np.linspace(s.min(), s.max(), 400)
        ax.plot(
            x,
            stats.norm.pdf(x, mu, sigma),
            color="#dc2626",
            lw=2,
            label=f"Normal(μ={mu:.3f}, σ={sigma:.3f})",
        )
        ax.axvline(s.mean(), color="black", lw=1, ls="--", alpha=0.7, label="mean")
        ax.axvline(s.median(), color="green", lw=1, ls=":", alpha=0.8, label="median")
        sk = s.skew()
        ax.set_title(
            f"{region} — {col} distribution  (n={len(s):,}, skew={sk:.2f}, {skew_label(sk)})"
        )
        ax.set_xlabel(col)
        ax.set_ylabel("density")
        ax.legend()
        ax.grid(alpha=0.3)
        fig.tight_layout()
        fig.savefig(CHARTS / f"{region}_{col}_hist.png", dpi=120)
        plt.close(fig)

    # 2) lat vs lon scatter (geographic footprint)
    fig, ax = plt.subplots(figsize=(7, 7))
    ax.scatter(df["lon"], df["lat"], s=2, alpha=0.25, color="#1d4ed8")
    ax.set_xlabel("lon")
    ax.set_ylabel("lat")
    ax.set_title(f"{region} — geographic footprint (n={n:,})")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(CHARTS / f"{region}_scatter.png", dpi=120)
    plt.close(fig)

    # 3) top-level category bar
    fig, ax = plt.subplots(figsize=(10, max(4, 0.35 * len(cat_top_counts))))
    cat_top_counts.sort_values().plot(kind="barh", ax=ax, color="#0ea5e9")
    ax.set_title(f"{region} — POI counts by top-level category")
    ax.set_xlabel("count")
    for i, v in enumerate(cat_top_counts.sort_values().values):
        ax.text(v, i, f" {v:,}", va="center", fontsize=8)
    fig.tight_layout()
    fig.savefig(CHARTS / f"{region}_category_top.png", dpi=120)
    plt.close(fig)

    # 4) top-15 specific subcategory bar
    top15 = cat_counts.head(15)
    fig, ax = plt.subplots(figsize=(10, 6))
    top15.sort_values().plot(kind="barh", ax=ax, color="#10b981")
    ax.set_title(f"{region} — top-15 specific categories")
    ax.set_xlabel("count")
    for i, v in enumerate(top15.sort_values().values):
        ax.text(v, i, f" {v:,}", va="center", fontsize=8)
    fig.tight_layout()
    fig.savefig(CHARTS / f"{region}_category_top15.png", dpi=120)
    plt.close(fig)

    # 5) seasonality pie
    fig, ax = plt.subplots(figsize=(6, 6))
    sc = season_counts.fillna("(missing)" if season_counts.index.isna().any() else None)
    labels = [str(x) if x is not None else "(missing)" for x in sc.index]
    ax.pie(sc.values, labels=labels, autopct="%1.1f%%", startangle=90)
    ax.set_title(f"{region} — seasonality breakdown")
    fig.tight_layout()
    fig.savefig(CHARTS / f"{region}_seasonality.png", dpi=120)
    plt.close(fig)

    # 6) top-15 cities bar
    top_cities = city_counts.head(15)
    fig, ax = plt.subplots(figsize=(10, 6))
    top_cities.sort_values().plot(kind="barh", ax=ax, color="#f59e0b")
    ax.set_title(f"{region} — top-15 cities by POI count")
    ax.set_xlabel("count")
    for i, v in enumerate(top_cities.sort_values().values):
        ax.text(v, i, f" {v:,}", va="center", fontsize=8)
    fig.tight_layout()
    fig.savefig(CHARTS / f"{region}_cities_top15.png", dpi=120)
    plt.close(fig)

    # ---- report markdown for this region ----------------------------------
    report_lines.append(f"\n## {region}  —  {n:,} records\n")
    miss = summary[region]["missing_per_field"]
    report_lines.append("**Missing values per field:** " + ", ".join(f"`{k}`={v:,}" for k, v in miss.items()) + "\n")

    report_lines.append("### Numeric distributions (lat, lon)\n")
    report_lines.append(
        "| field | n | mean | std | min | p25 | median | p75 | max | skew | kurtosis | D'Agostino p | normal @5%? |\n"
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|"
    )
    for col, st in numeric_stats.items():
        report_lines.append(
            f"| `{col}` | {st['count']:,} | {fmt(st['mean'])} | {fmt(st['std'])} | "
            f"{fmt(st['min'])} | {fmt(st['p25'])} | {fmt(st['median'])} | {fmt(st['p75'])} | "
            f"{fmt(st['max'])} | {st['skew']:.3f} | {st['kurtosis']:.3f} | "
            f"{st['normaltest_p']:.2e} | {'yes' if st['is_normal_5pct'] else 'no'} |"
        )
    for col, st in numeric_stats.items():
        report_lines.append(
            f"\n- `{col}` is **{skew_label(st['skew'])}** "
            f"(skew={st['skew']:.3f}, kurtosis={st['kurtosis']:.3f}). "
            f"D'Agostino normality p={st['normaltest_p']:.2e} → "
            f"{'fails to reject normality' if st['is_normal_5pct'] else 'rejects normality'} at α=0.05."
        )
    report_lines.append("")
    report_lines.append(f"![{region} lat hist](charts/{region}_lat_hist.png)")
    report_lines.append(f"![{region} lon hist](charts/{region}_lon_hist.png)")
    report_lines.append(f"![{region} scatter](charts/{region}_scatter.png)\n")

    report_lines.append("### Categories\n")
    report_lines.append(
        f"- Unique specific categories: **{summary[region]['category_unique']}**, "
        f"unique top-level categories: **{summary[region]['category_top_unique']}**\n"
    )
    report_lines.append("**Top-level category counts (full):**\n")
    report_lines.append("| category | count | % |\n|---|---:|---:|")
    for k, v in cat_top_counts.items():
        report_lines.append(f"| `{k}` | {v:,} | {v/n*100:.1f}% |")
    report_lines.append("\n**Top-15 specific categories:**\n")
    report_lines.append("| category | count | % |\n|---|---:|---:|")
    for k, v in cat_counts.head(15).items():
        report_lines.append(f"| `{k}` | {v:,} | {v/n*100:.1f}% |")
    report_lines.append(f"\n![{region} top-level categories](charts/{region}_category_top.png)")
    report_lines.append(f"![{region} top-15 categories](charts/{region}_category_top15.png)\n")

    report_lines.append("### Seasonality\n")
    report_lines.append("| seasonality | count | % |\n|---|---:|---:|")
    for k, v in season_counts.items():
        label = str(k) if pd.notna(k) else "(missing)"
        report_lines.append(f"| `{label}` | {v:,} | {v/n*100:.1f}% |")
    report_lines.append(f"\n![{region} seasonality](charts/{region}_seasonality.png)\n")

    report_lines.append("### Cities\n")
    report_lines.append(
        f"- Parsed cities for **{int(df['city'].notna().sum()):,} / {n:,}** rows "
        f"({df['city'].notna().mean()*100:.1f}%); unique cities = **{summary[region]['city_unique']}**.\n"
    )
    report_lines.append("**Top-15 cities by POI count:**\n")
    report_lines.append("| city | count | % of parsed |\n|---|---:|---:|")
    parsed_total = int(df["city"].notna().sum())
    for k, v in city_counts.head(15).items():
        report_lines.append(f"| `{k}` | {v:,} | {v/parsed_total*100:.1f}% |")
    report_lines.append(f"\n![{region} top cities](charts/{region}_cities_top15.png)\n")

    # cities x top-level category cross-tab (top 10 cities)
    top10_cities = city_counts.head(10).index
    cross = (
        df[df["city"].isin(top10_cities)]
        .groupby(["city", "category_top"])
        .size()
        .unstack(fill_value=0)
        .loc[top10_cities]
    )
    cross["TOTAL"] = cross.sum(axis=1)
    cross = cross.sort_values("TOTAL", ascending=False)
    report_lines.append("**Top-10 cities × top-level category (counts):**\n")
    header = "| city | " + " | ".join(cross.columns) + " |"
    sep = "|---|" + "|".join(["---:"] * len(cross.columns)) + "|"
    report_lines.append(header)
    report_lines.append(sep)
    for city, row in cross.iterrows():
        cells = " | ".join(f"{int(v):,}" for v in row.values)
        report_lines.append(f"| `{city}` | {cells} |")
    report_lines.append("")

# write outputs
with open(ROOT / "report.md", "w") as fp:
    fp.write("\n".join(report_lines))
with open(ROOT / "summary.json", "w") as fp:
    json.dump(summary, fp, indent=2, default=str)

# console digest
print("=" * 70)
print("ANALYSIS COMPLETE")
print("=" * 70)
for region, s in summary.items():
    print(f"\n[{region}] total = {s['total_records']:,}")
    print(f"  unique categories: {s['category_unique']}  "
          f"unique top-level: {s['category_top_unique']}  "
          f"unique cities: {s['city_unique']}")
    for col, st in s["numeric_stats"].items():
        print(f"  {col}: mean={st['mean']:.4f}, std={st['std']:.4f}, "
              f"skew={st['skew']:.3f} → {skew_label(st['skew'])}, "
              f"normal? {'yes' if st['is_normal_5pct'] else 'no'}")
print(f"\nCharts → {CHARTS}")
print(f"Report → {ROOT/'report.md'}")
print(f"Summary JSON → {ROOT/'summary.json'}")
