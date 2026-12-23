"""Build data/*.csv from the SingStat tables in archive/.    python3 scripts/build.py   (standard library only)

Stops if a row, unit or footnote it relies on changes, a year or month is missing, the months don't add up to the
year, or the fertility rate no longer follows from the rates by age.
"""
import csv, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIRST, SPLIT = 1960, 1980  # rates cover everyone before 1980, citizens and permanent residents from 1980
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def check(ok, message):
    if not ok:
        raise SystemExit(f"build: {message}")


def table(name):
    data = json.loads((ROOT / "archive" / f"{name}.json").read_text(encoding="utf-8"))["Data"]
    rows = {}
    for r in data["row"]:
        check(r["seriesNo"] not in rows, f"{name}: series {r['seriesNo']} appears twice")
        values = {}
        for c in r["columns"]:
            check(c["key"] not in values, f"{name}: {r['rowText']} {c['key']} appears twice")
            if re.fullmatch(r"\d+(\.\d+)?", c["value"].strip()):
                values[c["key"]] = c["value"].strip()
            else:
                check(c["value"].strip().lower() in ("", "-", "na", "n.a."), f"{name}: odd value {c['value']!r}")
        rows[r["seriesNo"]] = {"text": r["rowText"].strip(), "unit": r["uoM"], "note": r.get("footnote") or "", "v": values}
    return data["footnote"] or "", rows


def series(rows, number, text, unit):
    check(number in rows and rows[number]["text"] == text and rows[number]["unit"] == unit, f"series {number} is no longer {text!r} ({unit})")
    return rows[number]


def write(name, header, rows):
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(name, len(rows), "rows")


_, a = table("M810091")
FEMALE, THOUSAND = "Per Female", "Per Thousand Females"
AGES = ["15 - 19", "20 - 24", "25 - 29", "30 - 34", "35 - 39", "40 - 44", "45 - 49"]
tfr = series(a, "1", "Total Fertility Rate (TFR)", FEMALE)
age = {g.replace(" ", ""): series(a, f"1.{i}", f"{g} Years", THOUSAND) for i, g in enumerate(AGES, 1)}
ethnic = {g: series(a, f"1.{i}", g, FEMALE) for i, g in ((8, "Chinese"), (9, "Malays"), (10, "Indians"))}
grr = series(a, "2", "Gross Reproduction Rate", FEMALE)
nrr = series(a, "3", "Net Reproduction Rate", FEMALE)
cbr = series(a, "4", "Crude Birth Rate", "Per Thousand Residents")
births = series(a, "5", "Total Live-Births", "Number")
resident = series(a, "6", "Resident Live-Births", "Number")
citizen = series(a, "7", "Citizen Live-Births", "Number")
for s in [tfr, grr, nrr, cbr, *age.values(), *ethnic.values()]:
    check("prior to 1980 pertain to total population" in s["note"] and "1980 onwards pertain to resident population" in s["note"],
          f"footnote on who is covered changed: {s['text']}: {s['note']}")
for s in (births, resident, citizen):
    check("based on date of occurrence" in s["note"], f"footnote on occurrence changed: {s['text']}: {s['note']}")
_, m = table("M810741")
first_birth = series(m, "3", "Median Age Of Resident Mothers At First Birth", "Years")

last = max(int(y) for y in tfr["v"])
check(last >= 2025, f"last year is {last}")
years = [str(y) for y in range(FIRST, last + 1)]
for s in [tfr, grr, nrr, cbr, births, *ethnic.values(), *(s for g, s in age.items() if g != "45-49")]:
    check([y for y in years if y not in s["v"]] == [], f"years missing from {s['text']}")
for s in (resident, citizen, age["45-49"]):
    check(sorted(s["v"]) == [y for y in years if int(y) >= SPLIT], f"{s['text']} no longer runs from 1980")
check(sorted(first_birth["v"]) in ([y for y in years if int(y) >= 1990], [y for y in years[:-1] if int(y) >= 1990]), "median age years changed")
for y in years:
    implied = 5 * sum(float(s["v"].get(y, 0)) for s in age.values()) / 1000
    check(abs(implied - float(tfr["v"][y])) <= 0.015, f"{y}: fertility rate {tfr['v'][y]}, rates by age imply {implied:.3f}")
    if int(y) >= SPLIT:
        check(int(citizen["v"][y]) <= int(resident["v"][y]) <= int(births["v"][y]), f"{y}: citizen, resident and total births out of order")

covers = lambda y: "everyone" if int(y) < SPLIT else "residents"
write("births-and-fertility.csv",
      ["year", "total_fertility_rate", "births", "resident_births", "citizen_births", "crude_birth_rate", "gross_reproduction_rate",
       "net_reproduction_rate", "median_age_first_birth", "rates_cover"],
      [[y, tfr["v"][y], births["v"][y], resident["v"].get(y, ""), citizen["v"].get(y, ""), cbr["v"][y], grr["v"][y], nrr["v"][y],
        first_birth["v"].get(y, ""), covers(y)] for y in years])
write("fertility-by-age.csv", ["year", "age_group", "births_per_1000_women", "rates_cover"],
      [[y, g, s["v"][y], covers(y)] for y in years for g, s in age.items() if y in s["v"]])
write("fertility-by-ethnic-group.csv", ["year", "ethnic_group", "total_fertility_rate", "rates_cover"],
      [[y, g, s["v"][y], covers(y)] for y in years for g, s in ethnic.items()])

mnote, mt = table("M810051")
monthly = series(mt, "1", "Total Live-Births By Ethnic Group Of Father", "Number")["v"]
check("based on date of occurrence" in mnote, f"monthly footnote changed: {mnote}")
found = re.search(r"Data for ([\d ,and-]+) are based on date of registration", mnote)
check(found or "registration" not in mnote, f"monthly footnote changed: {mnote}")
registered = set(re.findall(r"\d{4}", found.group(1))) if found else set()
rows = []
for key, v in monthly.items():
    y, mon = key.split()
    rows.append([f"{y}-{MONTHS.index(mon) + 1:02d}", v, "registration" if y in registered else "occurrence"])
rows.sort()
ly, lm = map(int, rows[-1][0].split("-"))
check([r[0] for r in rows] == [f"{y}-{k:02d}" for y in range(FIRST, ly + 1) for k in range(1, 13) if (y, k) <= (ly, lm)], "months missing")
for y in years:
    if y not in registered:
        total = sum(int(r[1]) for r in rows if r[0][:4] == y)
        check(total == int(births["v"][y]), f"{y}: months add up to {total}, the year is {births['v'][y]}")
write("monthly-births.csv", ["month", "births", "counted_by"], rows)
