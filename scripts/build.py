"""Build data/*.csv from archive/AGGI_Table.csv (NOAA Annual Greenhouse Gas Index).
    python3 scripts/build.py        (standard library only)

index.csv: one row per year with the forcing of each gas group, the total, the CO2-equivalent
concentration and the index. forcing-by-gas.csv: the same forcings, one row per year and gas group,
with each group's share of the year's total. Stops if the columns change, a year is missing, the
gases don't sum to the total, or the index disagrees with total / 1990 total.
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEADER = ["Year", "CO2", "CH4", "N2O", "CFC*", "HCFCs", "HFCs*", "Total", "Total", "1990 = 1", "change *"]
COLS = ["co2", "ch4", "n2o", "cfcs", "hcfcs", "hfcs", "total", "co2_equivalent_ppm", "aggi", "aggi_change"]
GASES = {"co2": "Carbon dioxide", "ch4": "Methane", "n2o": "Nitrous oxide", "cfcs": "CFCs",
         "hcfcs": "HCFCs", "hfcs": "HFCs"}

rows = []
with open(ROOT / "archive" / "AGGI_Table.csv", newline="", encoding="utf-8-sig") as f:
    lines = [[c.strip() for c in r] for r in csv.reader(f) if any(c.strip() for c in r)]
start = next((i for i, r in enumerate(lines) if r[0] == "Year"), None)
if start is None or lines[start] != HEADER:
    raise SystemExit(f"build: header changed: {lines[:3]}")
for r in lines[start + 1:]:
    if not r[0].isdigit():
        raise SystemExit(f"build: unexpected row {r}")
    rows.append({"year": int(r[0]), **dict(zip(COLS, r[1:]))})
rows[0]["aggi_change"] = ""  # NOAA prints 0 for the first year, which has no year before it
years = [r["year"] for r in rows]
if years != list(range(1979, years[-1] + 1)):
    raise SystemExit(f"build: years not continuous from 1979: {years}")
base = float(next(r for r in rows if r["year"] == 1990)["total"])
for r in rows:
    s, t = sum(float(r[g]) for g in GASES), float(r["total"])
    if abs(s - t) > 0.006:
        raise SystemExit(f"build: {r['year']}: gases sum to {s:.3f}, total {t}")
    if abs(t / base - float(r["aggi"])) > 0.0015:
        raise SystemExit(f"build: {r['year']}: index {r['aggi']} vs {t / base:.4f}")

(ROOT / "data").mkdir(exist_ok=True)
with open(ROOT / "data" / "index.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", *COLS])
    w.writerows([[r["year"], *[r[c] for c in COLS]] for r in rows])
with open(ROOT / "data" / "forcing-by-gas.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "gas", "forcing", "share"])
    for r in rows:
        for g, name in GASES.items():
            w.writerow([r["year"], name, r[g], f"{100 * float(r[g]) / float(r['total']):.1f}"])
print(f"{len(rows)} years to {years[-1]}")
