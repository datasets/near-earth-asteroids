"""Build data/*.csv from archive/sbdb-neo.json (NASA/JPL Small-Body Database).
    python3 scripts/build.py        (standard library only)

  data/near-earth-asteroids.csv   one row per near-Earth asteroid (comets are left out)
  data/neas-found-per-year.csv    asteroids by year of first observation, by size band
Size bands use absolute magnitude H, as NASA's CNEOS does: H <= 17.75 is about 1 km or larger,
17.75 < H <= 22.0 about 140 m to 1 km, H > 22.0 smaller than about 140 m. The year is the year of
the first observation in the database, which for some objects is an archival "precovery" image
taken before the discovery. The current calendar year is partial. The build stops if the fields
change, a designation repeats, or a date or magnitude does not parse. A few first-observation dates
are known only to the year or month in the source ('2008-??-??'); they are written as '2008' or '2008-05'.
"""
import collections, csv, datetime, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ORBIT = {"APO": "Apollo", "AMO": "Amor", "ATE": "Aten", "IEO": "Atira"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


d = json.load(open(ROOT / "archive" / "sbdb-neo.json"))
fields = d["fields"]
seen, rows = set(), []
for rec in d["data"]:
    r = dict(zip(fields, rec))
    if not r["kind"].startswith("a"):
        continue  # comets
    if r["pdes"] in seen:
        fail(f"repeated designation {r['pdes']}")
    seen.add(r["pdes"])
    if r["neo"] != "Y" or r["class"] not in ORBIT:
        fail(f"{r['pdes']}: unexpected neo flag or class {r['neo']} {r['class']}")
    fo = r["first_obs"]
    if not (len(fo) == 10 and fo[:4].isdigit() and (fo[4:].replace("?", "0") == "-00-00" or datetime.date.fromisoformat(fo.replace("??", "01")))):
        fail(f"{r['pdes']}: bad first_obs {fo}")
    h = float(r["H"]) if r["H"] not in (None, "") else None
    band = "" if h is None else ("1 km and larger" if h <= 17.75 else "140 m to 1 km" if h <= 22.0 else "smaller than 140 m")
    rows.append({"designation": r["pdes"], "name": r["full_name"].strip(), "first_observed": fo.replace("-??", ""),
                 "absolute_magnitude": r["H"] or "", "diameter_km": r["diameter"] or "", "size_band": band,
                 "potentially_hazardous": "true" if r["pha"] == "Y" else "false", "orbit_class": ORBIT[r["class"]]})
rows.sort(key=lambda r: (r["first_observed"], r["designation"]))

per_year = collections.OrderedDict()
for r in rows:
    y = int(r["first_observed"][:4])
    c = per_year.setdefault(y, {"year": y, "total": 0, "size_1km_plus": 0, "size_140m_to_1km": 0, "size_under_140m": 0, "size_unknown": 0, "potentially_hazardous": 0})
    c["total"] += 1
    c[{"1 km and larger": "size_1km_plus", "140 m to 1 km": "size_140m_to_1km", "smaller than 140 m": "size_under_140m", "": "size_unknown"}[r["size_band"]]] += 1
    c["potentially_hazardous"] += r["potentially_hazardous"] == "true"
years = list(range(min(per_year), max(per_year) + 1))
table = [per_year.get(y, {"year": y, "total": 0, "size_1km_plus": 0, "size_140m_to_1km": 0, "size_under_140m": 0, "size_unknown": 0, "potentially_hazardous": 0}) for y in years]


def write(name, data):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(data[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(data)
    print(f"data/{name}: {len(data)} rows")


write("near-earth-asteroids.csv", rows)
write("neas-found-per-year.csv", table)
