"""Download every known near-Earth object from the NASA/JPL Small-Body Database Query API.
    python3 scripts/fetch.py        (standard library only)

One request (about 3.4 MB of JSON, no key): https://ssd-api.jpl.nasa.gov/sbdb_query.api with
sb-group=neo and fields designation, full name, kind, first observation date, absolute magnitude H,
diameter, potentially-hazardous flag, orbit class. Writes archive/sbdb-neo.json and
archive/sources.json (URL, bytes, sha256, date). The raw JSON is not committed (see .gitignore); sources.json records its sha256.
Requests carry an identified User-Agent with a project contact; no personal details.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://ssd-api.jpl.nasa.gov/sbdb_query.api?fields=pdes,full_name,kind,first_obs,H,diameter,pha,class,neo&sb-group=neo"

for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=120) as r:
            body = r.read()
        break
    except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {URL}: {e}")
        time.sleep(15 * attempt)
d = json.loads(body)
if d.get("fields") != ["pdes", "full_name", "kind", "first_obs", "H", "diameter", "pha", "class", "neo"] or d.get("count", 0) < 40000:
    raise SystemExit(f"fetch: unexpected response: fields {d.get('fields')}, count {d.get('count')}")
(ARCHIVE / "sbdb-neo.json").write_bytes(body)
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "count": d["count"],
        "files": [{"name": "sbdb-neo.json", "url": URL, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}]}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
print(f"{d['count']} objects")
