"""Download NOAA's Annual Greenhouse Gas Index table into archive/.
    python3 scripts/fetch.py        (standard library only)

Writes archive/AGGI_Table.csv as downloaded and archive/sources.json (URL, bytes, sha256, date).
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://gml.noaa.gov/aggi/AGGI_Table.csv"

for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=60) as r:
            body = r.read()
        break
    except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {URL}: {e}")
        time.sleep(5 * attempt)
(ARCHIVE / "AGGI_Table.csv").write_bytes(body)
print(f"{URL}: {len(body)} bytes")
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA,
        "files": [{"name": "AGGI_Table.csv", "url": URL, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}]}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
