"""Add an ISO3166Alpha2 column to data/codes-all.csv so it joins to core/country-codes.

Entities are looked up in scripts/entity-iso3166-alpha2.csv (entity names upper-cased, "(THE)" and extra spaces
removed). The lookup was built from core/country-codes (its ISO4217-currency_country_name column) plus historical
names of places that still have an ISO 3166-1 code (Burma, Swaziland, Zaire ...). Dissolved states (USSR, Yugoslavia),
funds, metals and international bodies are left blank. A new entity not in the lookup is left blank and reported.

Run by runall.sh after the CSV is built:  python3 add_iso3166.py
"""
import csv, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent / "data" / "codes-all.csv"


def norm(s):
    return re.sub(r"\s+", " ", s.replace("\xa0", " ").replace("(THE)", "")).strip().upper()


def main():
    lookup = {r["entity"]: r["iso3166_alpha2"] for r in csv.DictReader(open(HERE / "entity-iso3166-alpha2.csv", encoding="utf-8"))}
    with open(DATA, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fields = [c for c in reader.fieldnames if c != "ISO3166Alpha2"] + ["ISO3166Alpha2"]
        rows = list(reader)
    missing = set()
    for r in rows:
        key = norm(r["Entity"])
        if key not in lookup:
            missing.add(r["Entity"])
        r["ISO3166Alpha2"] = lookup.get(key, "")
    with open(DATA, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    if missing:
        print("not in scripts/entity-iso3166-alpha2.csv (left blank):", sorted(missing))


if __name__ == "__main__":
    main()
