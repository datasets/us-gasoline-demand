#!/usr/bin/env python3
"""How much gasoline, diesel, jet fuel and other oil products the US uses each week, from the US Energy Information
Administration's "product supplied" table.

pip install xlrd==2.0.1
python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
"""
import csv, datetime, gzip, re, sys, time, urllib.request
from pathlib import Path
import xlrd
ROOT = Path(__file__).resolve().parent.parent
URL = "https://www.eia.gov/dnav/pet/xls/PET_CONS_WPSUP_K_W.xls"
RAW, OUT = ROOT / "archive" / "pet_cons_wpsup_k_w.xls.gz", ROOT / "data" / "weekly.csv"
live, START = "--offline" not in sys.argv, "1991-02-08"
HOLE = ("total", "1991-05-03")   # the source has no total for this week
# column: (series, the source's name for it, first week, lowest and highest plausible value)
COLS = {"total": ("WRPUPUS2", "Petroleum Products", START, 12000, 27000), "gasoline": ("WGFUPUS2", "Finished Motor Gasoline", START, 4500, 12000), "diesel": ("WDIUPUS2", "Distillate Fuel Oil", START, 1800, 6000), "jet_fuel": ("WKJUPUS2", "Kerosene-Type Jet Fuel", START, 200, 3000),
        "propane": ("WPRUP_NUS_2", "Propane and Propylene", "2004-04-09", 100, 3500), "residual_fuel_oil": ("WREUPUS2", "Residual Fuel Oil", START, -400, 2500), "other": ("WWOUP_NUS_2", "Other Oils", "2004-04-09", 1500, 8500)}
if live:
    for i in range(5):
        try: raw = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "DataHub (+https://datahub.io)"}), timeout=180).read(); break
        except OSError:
            if i == 4: raise
            time.sleep(15 * (i + 1))
    xlrd.open_workbook(file_contents=raw).sheet_by_name("Data 1"); RAW.write_bytes(gzip.compress(raw, 9, mtime=0))
book = xlrd.open_workbook(file_contents=gzip.decompress(RAW.read_bytes())); s = book.sheet_by_name("Data 1")
days = [xlrd.xldate_as_datetime(s.cell_value(r, 0), book.datemode).date().isoformat() for r in range(3, s.nrows)]; V = {}
for c in range(1, s.ncols):
    code, name = str(s.cell_value(1, c)).strip(), re.sub(r"\s+", " ", str(s.cell_value(2, c))).strip()
    col = next((k for k, v in COLS.items() if v[0] == code), None); assert col, ("new series", code, name)
    assert name == f"Weekly U.S. Product Supplied of {COLS[col][1]} (Thousand Barrels per Day)", ("series changed", code, name)
    V[col] = {d: s.cell_value(r + 3, c) for r, d in enumerate(days) if s.cell_type(r + 3, c) == xlrd.XL_CELL_NUMBER}
assert set(V) == set(COLS), ("series gone", set(COLS) - set(V))
weeks = [d for d in days if d >= START]; day = datetime.date.fromisoformat
assert weeks[0] == START and len(weeks) >= 1872 and all((day(b) - day(a)).days == 7 for a, b in zip(weeks, weeks[1:])), "a week missing"
if live: assert (datetime.date.today() - day(weeks[-1])).days <= 24, ("source has stopped", weeks[-1])
rows = []
for i, w in enumerate(weeks):
    for c, (_, _, start, lo, hi) in COLS.items(): assert w not in V[c] and (w < start or (c, w) == HOLE) or w in V[c] and lo <= V[c][w] <= hi, ("missing or implausible", c, w, V[c].get(w))
    if w >= "2004-04-09": assert abs(sum(V[c][w] for c in COLS if c != "total") - V["total"][w]) <= 5, ("fuels do not add up to the total", w)
    mean = lambda c, n: f"{sum(V[c][x] for x in weeks[i - n + 1:i + 1]) / n:.0f}" if i >= n - 1 else ""
    rows.append({"week": w, **{c: f"{V[c][w]:.0f}" if w in V[c] else "" for c in COLS}, "gasoline_4_week_average": mean("gasoline", 4), "gasoline_52_week_average": mean("gasoline", 52), "diesel_52_week_average": mean("diesel", 52), "jet_fuel_4_week_average": mean("jet_fuel", 4)})
with open(OUT, "w", newline="") as h: w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
print(len(rows), "weeks to", rows[-1])
