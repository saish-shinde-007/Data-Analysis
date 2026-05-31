"""Detect records whose `name`/`name_alt` contain a category keyword that
disagrees with the assigned `category`, and suggest the keyword as the
corrected sub-category.

Rules:
1. Vocabulary = every value (right side of '=') that appears in either file's
   `category`, plus a small set of user-flagged extras (e.g. "gate") that
   commonly appear in names but not in this dataset's tags.
2. Match each keyword as a whole word (case-insensitive). Multi-token values
   like `fast_food` match "fast food", "fast-food", "fastfood", "fast_food".
3. For each record, scan name + name_alt. Rank all matches by:
       (a) length (longer = more specific) DESC,
       (b) earliest occurrence in text ASC.
   The top ranked match is the "primary" keyword; if it differs from the
   assigned sub-category, flag the record.
4. The suggested full-category preserves the canonical OSM mapping
   (e.g. atm -> amenity=bank when value is "bank").

Outputs:
    report_mismatches.md          - human report (counts, top transitions, samples)
    us-tx_mismatches.csv          - all flagged TX records
    tw_mismatches.csv             - all flagged TW records
    us-tx_corrected.json          - TX records with `category` rewritten + audit fields
    tw_corrected.json             - TW records with `category` rewritten + audit fields
"""
from __future__ import annotations

import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("/Users/saishshinde/Desktop/Data Analysis")
FILES = {"us-tx": ROOT / "us-tx.json", "tw": ROOT / "tw.json"}

# --- vocabulary -------------------------------------------------------------

# user-mentioned extras that may appear in names but aren't an assigned category
# in this dataset. Keep small and obvious; expand only on user request.
EXTRA_KEYWORDS = {"gate"}

# generic English words that ARE also OSM category values but produce too many
# false positives when matched in free-form names. Skip them as keyword targets.
# The category itself is still valid — we just don't *suggest* it from a name.
SKIP_KEYWORDS = {
    "park",         # "Park Avenue", "Hyde Park Hotel" -> not actually a park
    "place_of_worship",
    "services",
    "business",
    "company",
    "car",          # "Car Wash", "Car Rental" — too generic; we have car_wash etc.
    "sport",        # "Sport Bar" — already have sports_centre, sports_hall
    "station",      # too generic — "Gas Station", "Police Station" already covered specifically
    "general_shop",
}

# (assigned_value, suggested_value) pairs we suppress because the suggested
# keyword is just a parent or component of the more specific assigned tag.
# A "Banfield Pet Hospital" really IS a veterinary, even if the name says hospital.
SUPPRESS_PAIRS: set[tuple[str, str]] = {
    ("place_of_worship", "church"),
    ("place_of_worship", "chapel"),
    ("place_of_worship", "temple"),
    ("place_of_worship", "mosque"),
    ("place_of_worship", "synagogue"),
    ("veterinary", "hospital"),
    ("veterinary", "clinic"),
    ("veterinary", "doctors"),
    ("veterinary", "pharmacy"),
    ("kindergarten", "school"),
    ("driving_school", "school"),
    ("hospital", "clinic"),
    ("clinic", "doctors"),
    ("supermarket", "grocery"),
    ("supermarket", "convenience"),
    ("convenience", "grocery"),
    ("convenience", "supermarket"),
    ("department_store", "clothes"),
    ("fast_food", "restaurant"),
    ("food_court", "restaurant"),
    ("food_court", "fast_food"),
    ("coffee_shop", "cafe"),
    ("cafe", "coffee_shop"),
    ("parcel_locker", "post_office"),
    ("post_office", "parcel_locker"),
    ("hotel", "motel"),
    ("motel", "hotel"),
    ("hostel", "hotel"),
    ("hostel", "motel"),
    ("guest_house", "hotel"),
    ("guest_house", "motel"),
    ("apartment", "hotel"),
    ("apartment", "motel"),
    ("apartment", "residential"),
    ("resort", "hotel"),
    ("beach_resort", "resort"),
    ("beach_resort", "beach"),
    ("beach_resort", "hotel"),
    ("truck_stop", "truck"),
    ("truck_stop", "fuel"),
    ("rest_area", "rest_area"),
    ("water_park", "swimming_pool"),
    ("theme_park", "amusement_arcade"),
    ("nature_reserve", "garden"),
    ("attraction", "museum"),
    ("attraction", "gallery"),
    ("attraction", "theme_park"),
    ("museum", "gallery"),
    ("ferry_terminal", "terminal"),
    ("aerodrome", "terminal"),
    ("aerodrome", "gate"),
    # car-related: "Car Repair Shop" tagged car_repair correctly mentions both
    ("car_repair", "tyres"),
    ("tyres", "car_repair"),
    # sports facilities
    ("sports_centre", "sports_hall"),
    ("sports_hall", "sports_centre"),
    ("fitness_centre", "fitness_station"),
    ("fitness_centre", "sports_centre"),
    # therapist / physio overlap
    ("therapist", "physiotherapist"),
    ("physiotherapist", "therapist"),
    ("dentist", "doctors"),
    ("dentist", "clinic"),
    # education
    ("college", "school"),
    ("university", "college"),
    ("university", "school"),
    # English-name overlaps that aren't real mis-tags
    ("biergarten", "garden"),
    ("biergarten", "bar"),
    ("biergarten", "pub"),
    ("biergarten", "restaurant"),
    ("cinema", "theatre"),     # "AMC Theatres" is still a cinema
    ("theatre", "cinema"),
    ("holiday_rental", "beach"),
    ("holiday_rental", "garden"),
    ("holiday_rental", "resort"),
    ("holiday_rental", "apartment"),
    ("caravan_site", "resort"),
    ("caravan_site", "park"),
    ("camp_site", "park"),
    ("childcare", "school"),
    ("childcare", "kindergarten"),
    ("sports_hall", "school"),
    ("sports_centre", "school"),
    ("doctors", "clinic"),
    ("doctors", "hospital"),
    ("restaurant", "cafe"),    # restaurants often have "Cafe" in name
    ("restaurant", "bar"),     # bar+grill restaurants
    ("restaurant", "pub"),
    ("restaurant", "grill"),   # not in vocab anyway
    ("restaurant", "kitchen"),
    ("emergency_ward_entrance", "hospital"),
    ("emergency_ward_entrance", "clinic"),
    ("bus_station", "terminal"),
    ("coffee_shop", "bar"),
    ("coffee_shop", "restaurant"),
    ("residential", "apartment"),
    ("residential", "hotel"),
    # hotel/lodging names commonly contain decorative words
    ("hotel", "garden"),
    ("hotel", "park"),         # hotel "Garden Park" tags
    ("hotel", "resort"),
    ("hotel", "spa"),          # not in vocab anyway
    ("hotel", "cafe"),
    ("hotel", "restaurant"),
    ("hotel", "bar"),
    ("hotel", "club"),
    ("motel", "garden"),
    ("hostel", "garden"),
    ("guest_house", "garden"),
    # generic establishment-name decorations
    ("museum", "gallery"),
    ("gallery", "museum"),
    ("library", "school"),
    ("library", "college"),
    ("attraction", "garden"),
    ("attraction", "park"),
    ("attraction", "monument"),
    # office/company name decorations
    ("estate_agent", "office"),
    ("insurance", "office"),
    ("lawyer", "office"),
    ("notary", "office"),
    ("consulting", "office"),
    ("employment_agency", "office"),
    ("diplomatic", "office"),
    ("government", "office"),
    ("post_office", "office"),
    # shop subtypes share the word "shop" with each other (handled below)
    ("clothes", "department_store"),
    ("supermarket", "convenience"),
    ("supermarket", "department_store"),
    ("convenience", "supermarket"),
    ("convenience", "department_store"),
    # leisure overlaps
    ("garden", "park"),
    ("nature_reserve", "park"),
    ("playground", "park"),
    ("stadium", "sports_centre"),
    ("stadium", "sports_hall"),
    ("swimming_pool", "sports_centre"),
    ("ice_rink", "sports_centre"),
    ("golf_course", "park"),
    ("miniature_golf", "golf_course"),
    # banks may have ATM in name but assigned bank — that's fine
    ("bank", "atm"),
    # location modifiers / brand names that aren't the entity's true type
    ("bank", "convenience"),     # "First Convenience Bank"
    ("hospital", "university"),  # "University Hospital" is still a hospital
    ("hospital", "college"),
    ("library", "university"),   # university library is still a library
    ("library", "college"),
    ("library", "school"),
    ("bar", "hotel"),            # hotel bar still a bar
    ("bar", "motel"),
    ("bar", "restaurant"),
    ("cafe", "hotel"),
    ("restaurant", "hotel"),
    ("restaurant", "motel"),
    ("clinic", "hospital"),
    ("clinic", "university"),
    ("pharmacy", "hospital"),
    ("pharmacy", "clinic"),
    ("pharmacy", "supermarket"),
    # marina+resort combos — keep as-is, user can decide
    ("resort", "marina"),
    ("marina", "resort"),
    # winery+brewery combos
    ("winery", "brewery"),
    ("brewery", "winery"),
}


def is_token_subset(suggested: str, assigned: str) -> bool:
    """suggested is just a token of an underscore-joined assigned value."""
    return "_" in assigned and suggested in assigned.split("_")


def build_vocab(records_by_region: dict[str, list]) -> tuple[set[str], dict[str, str]]:
    """Return (vocab values, value -> canonical full-category)."""
    vocab: set[str] = set()
    value_to_full: dict[str, Counter] = defaultdict(Counter)
    for recs in records_by_region.values():
        for r in recs:
            c = r.get("category") or ""
            if "=" in c:
                top, val = c.split("=", 1)
                vocab.add(val)
                value_to_full[val][f"{top}={val}"] += 1
    # canonical full = most common full-category for each value
    canonical = {v: counts.most_common(1)[0][0] for v, counts in value_to_full.items()}
    # extras get a synthetic top-level since they're not in vocab
    for kw in EXTRA_KEYWORDS:
        vocab.add(kw)
        canonical.setdefault(kw, f"unknown={kw}")
    return vocab - SKIP_KEYWORDS, canonical


# --- pattern building -------------------------------------------------------


def make_pattern(value: str) -> re.Pattern:
    parts = value.split("_")
    if len(parts) == 1:
        return re.compile(r"\b" + re.escape(parts[0]) + r"\b", re.IGNORECASE)
    # multi-token: optional [space|underscore|hyphen|nothing] between tokens
    sep = r"[ _\-]?"
    return re.compile(r"\b" + sep.join(re.escape(p) for p in parts) + r"\b", re.IGNORECASE)


# --- detection --------------------------------------------------------------


def detect(records: list[dict], region: str, patterns: dict[str, re.Pattern],
           canonical: dict[str, str]) -> list[dict]:
    flagged: list[dict] = []
    for idx, r in enumerate(records):
        name = (r.get("name") or "").strip()
        alt_raw = r.get("name_alt")
        if isinstance(alt_raw, list):
            alt = " ".join(str(x) for x in alt_raw if x).strip()
        else:
            alt = (alt_raw or "").strip()
        text = f"{name} {alt}".strip()
        if not text:
            continue
        cat = r.get("category") or ""
        cat_value = cat.split("=", 1)[1] if "=" in cat else ""

        # collect (start, value, len) for every keyword found
        hits: list[tuple[int, str, int]] = []
        for value, pat in patterns.items():
            for m in pat.finditer(text):
                hits.append((m.start(), value, len(m.group(0))))
        if not hits:
            continue

        # rank: longest first, then leftmost
        hits.sort(key=lambda x: (-x[2], x[0]))
        ranked_values: list[str] = []
        seen = set()
        for _, v, _ in hits:
            if v not in seen:
                ranked_values.append(v)
                seen.add(v)

        # CORE RULE: only flag if the TOP-ranked match disagrees with the
        # assigned value. If the longest in-name keyword IS the assigned
        # category, the tag agrees with the name — no fix needed.
        top = ranked_values[0]
        if top == cat_value:
            continue
        suggestion = top

        # suppression: parent→child or token-subset shouldn't be flagged
        if (cat_value, suggestion) in SUPPRESS_PAIRS:
            continue
        if is_token_subset(suggestion, cat_value):
            continue

        # confidence: high if assigned keyword is ALSO present somewhere in
        # the name (means name has BOTH — clear mis-tag signal, like "Bank ATM").
        # medium if the assigned keyword is absent from the name entirely.
        assigned_in_name = cat_value in ranked_values
        confidence = "high" if assigned_in_name else "medium"

        flagged.append({
            "region": region,
            "row": idx,
            "name": name,
            "name_alt": alt or None,
            "address": r.get("address"),
            "current_category": cat,
            "suggested_value": suggestion,
            "suggested_category": canonical.get(suggestion, f"unknown={suggestion}"),
            "all_keywords_in_name": ",".join(ranked_values),
            "confidence": confidence,
        })
    return flagged


# --- main -------------------------------------------------------------------


def main() -> None:
    records_by_region = {region: json.load(open(p)) for region, p in FILES.items()}
    vocab, canonical = build_vocab(records_by_region)
    patterns = {v: make_pattern(v) for v in vocab}

    print(f"Vocabulary size: {len(vocab)}")
    print(f"Skipped (too generic): {sorted(SKIP_KEYWORDS)}")
    print(f"Extras added: {sorted(EXTRA_KEYWORDS)}")
    print()

    all_flagged: dict[str, list[dict]] = {}
    for region, recs in records_by_region.items():
        flagged = detect(recs, region, patterns, canonical)
        all_flagged[region] = flagged
        print(f"[{region}] total={len(recs):,}  flagged={len(flagged):,} "
              f"({len(flagged)/len(recs)*100:.1f}%)")

    # ---- write CSVs ---------------------------------------------------------
    for region, flagged in all_flagged.items():
        out = ROOT / f"{region}_mismatches.csv"
        with open(out, "w", newline="", encoding="utf-8") as fp:
            w = csv.DictWriter(fp, fieldnames=[
                "region", "row", "confidence", "name", "name_alt", "address",
                "current_category", "suggested_value", "suggested_category",
                "all_keywords_in_name",
            ])
            w.writeheader()
            for row in flagged:
                w.writerow(row)
        print(f"  wrote {out.name} ({len(flagged):,} rows)")

    # ---- write corrected JSON ----------------------------------------------
    for region, recs in records_by_region.items():
        flagged_by_row = {f["row"]: f for f in all_flagged[region]}
        corrected = []
        for i, r in enumerate(recs):
            r2 = dict(r)
            f = flagged_by_row.get(i)
            if f:
                r2["category_original"] = r["category"]
                r2["category"] = f["suggested_category"]
                r2["category_correction_confidence"] = f["confidence"]
            corrected.append(r2)
        out = ROOT / f"{region}_corrected.json"
        with open(out, "w", encoding="utf-8") as fp:
            json.dump(corrected, fp, ensure_ascii=False, indent=2)
        print(f"  wrote {out.name}")

    # ---- markdown report ---------------------------------------------------
    lines: list[str] = ["# Mis-categorized POI report\n"]
    lines.append(
        "Detection rule: scan `name` + `name_alt` for any known sub-category "
        "keyword (whole-word, case-insensitive). If the longest/leftmost match "
        "differs from the assigned `category`, flag the record. Confidence is "
        "**high** when both the assigned keyword *and* a competing keyword "
        "appear in the name (e.g. \"Bank ATM\" tagged as `atm`); **medium** "
        "when only the competing keyword appears.\n"
    )
    lines.append(f"- Vocabulary: **{len(vocab)}** sub-category values "
                 f"(135 from data + extras {sorted(EXTRA_KEYWORDS)} "
                 f"− generics {sorted(SKIP_KEYWORDS)})\n")

    for region, flagged in all_flagged.items():
        n_total = len(records_by_region[region])
        lines.append(f"\n## {region}  —  {len(flagged):,} flagged of {n_total:,} "
                     f"({len(flagged)/n_total*100:.1f}%)\n")

        conf_counter = Counter(f["confidence"] for f in flagged)
        lines.append(f"- High-confidence: **{conf_counter['high']:,}**  •  "
                     f"Medium-confidence: **{conf_counter['medium']:,}**\n")

        # top transitions
        trans = Counter((f["current_category"], f["suggested_category"]) for f in flagged)
        lines.append("### Top 20 transitions (current → suggested)\n")
        lines.append("| current | suggested | count |")
        lines.append("|---|---|---:|")
        for (cur, sug), cnt in trans.most_common(20):
            lines.append(f"| `{cur}` | `{sug}` | {cnt:,} |")

        # samples for the top 5 transitions
        lines.append("\n### Sample records for top 5 transitions\n")
        top5 = [pair for pair, _ in trans.most_common(5)]
        for cur, sug in top5:
            samples = [f for f in flagged
                       if f["current_category"] == cur and f["suggested_category"] == sug][:5]
            lines.append(f"\n**`{cur}` → `{sug}`** ({trans[(cur,sug)]} records). Examples:\n")
            for s in samples:
                alt = f" / alt: \"{s['name_alt']}\"" if s["name_alt"] else ""
                lines.append(f"- `{s['name']}`{alt}  —  {s['address']}  "
                             f"_(matched: {s['all_keywords_in_name']}, conf: {s['confidence']})_")

    out = ROOT / "report_mismatches.md"
    with open(out, "w", encoding="utf-8") as fp:
        fp.write("\n".join(lines))
    print(f"\nreport_mismatches.md written  →  {out}")


if __name__ == "__main__":
    main()
