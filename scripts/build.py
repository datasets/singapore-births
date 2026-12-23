"""Build data/*.csv from the data.gov.sg tables in archive/.    python3 scripts/build.py   (standard library only)

Stops if a row or a note it relies on changes, a year or month is missing, the months don't add up to the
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
    """Rows of a data.gov.sg table in order, as (indented?, row name, {period: value}), and its notes."""
    notes = json.loads((ROOT / "archive" / f"{name}-notes.json").read_text(encoding="utf-8"))["description"]
    rows = []
    with open(ROOT / "archive" / f"{name}.csv", newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        head = next(reader)
        check(head[0] == "DataSeries" and len(set(head)) == len(head), f"{name}: unexpected columns {head[:3]}")
        for line in reader:
            check(len(line) == len(head), f"{name}: {line[0]!r} has {len(line)} cells, not {len(head)}")
            values = {}
            for period, v in zip(head[1:], map(str.strip, line[1:])):
                if re.fullmatch(r"\d+(\.\d+)?", v):
                    values[period] = v
                else:
                    check(v.lower() in ("", "-", "na", "n.a."), f"{name}: odd value {v!r}")
            rows.append((line[0].startswith(" "), line[0].strip(), values))
    return notes, rows


def write(name, header, rows):
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(name, len(rows), "rows")


_, a = table("births-and-fertility-rates")
AGES = ["15 - 19", "20 - 24", "25 - 29", "30 - 34", "35 - 39", "40 - 44", "45 - 49"]
ETHNIC = ["Chinese", "Malays", "Indians"]
EXPECTED = [(False, "Total Fertility Rate (TFR)"), *((True, f"{g} Years") for g in AGES), *((True, g) for g in ETHNIC),
            *((False, s) for s in ("Gross Reproduction Rate", "Net Reproduction Rate", "Crude Birth Rate", "Total Live-Births",
                                   "Resident Live-Births", "Citizen Live-Births"))]
check([(r[0], r[1]) for r in a] == EXPECTED, f"rows of the yearly table changed: {[r[1] for r in a]}")
S = {r[1]: r[2] for r in a}
tfr, grr, nrr, cbr = (S[k] for k in ("Total Fertility Rate (TFR)", "Gross Reproduction Rate", "Net Reproduction Rate", "Crude Birth Rate"))
births, resident, citizen = (S[k] for k in ("Total Live-Births", "Resident Live-Births", "Citizen Live-Births"))
age = {g.replace(" ", ""): S[f"{g} Years"] for g in AGES}
ethnic = {g: S[g] for g in ETHNIC}
_, m = table("median-age-first-birth")
first_birth = {r[1]: r[2] for r in m}.get("Median Age Of Resident Mothers At First Birth")
check(first_birth, "median age row missing")

last = max(int(y) for y in tfr)
check(last >= 2025, f"last year is {last}")
years = [str(y) for y in range(FIRST, last + 1)]
FROM_1980 = ("45 - 49 Years", "Resident Live-Births", "Citizen Live-Births")
for g, s in S.items():
    check(sorted(s) == [y for y in years if g not in FROM_1980 or int(y) >= SPLIT], f"{g}: years missing or added")
check(sorted(first_birth) in ([y for y in years if int(y) >= 1990], [y for y in years[:-1] if int(y) >= 1990]), "median age years changed")
for y in years:
    implied = 5 * sum(float(s.get(y, 0)) for s in age.values()) / 1000
    check(abs(implied - float(tfr[y])) <= 0.015, f"{y}: fertility rate {tfr[y]}, rates by age imply {implied:.3f}")
    if int(y) >= SPLIT:
        check(int(citizen[y]) <= int(resident[y]) <= int(births[y]), f"{y}: citizen, resident and total births out of order")

covers = lambda y: "everyone" if int(y) < SPLIT else "residents"
write("births-and-fertility.csv",
      ["year", "total_fertility_rate", "births", "resident_births", "citizen_births", "crude_birth_rate", "gross_reproduction_rate",
       "net_reproduction_rate", "median_age_first_birth", "rates_cover"],
      [[y, tfr[y], births[y], resident.get(y, ""), citizen.get(y, ""), cbr[y], grr[y], nrr[y],
        first_birth.get(y, ""), covers(y)] for y in years])
write("fertility-by-age.csv", ["year", "age_group", "births_per_1000_women", "rates_cover"],
      [[y, g, s[y], covers(y)] for y in years for g, s in age.items() if y in s])
write("fertility-by-ethnic-group.csv", ["year", "ethnic_group", "total_fertility_rate", "rates_cover"],
      [[y, g, s[y], covers(y)] for y in years for g, s in ethnic.items()])

mnote, mt = table("live-births-monthly")
check(mt[0][:2] == (False, "Total Live-Births By Ethnic Group Of Father"), f"first monthly row is now {mt[0][1]!r}")
monthly = mt[0][2]
check("based on date of occurrence" in mnote, f"monthly footnote changed: {mnote}")
found = re.search(r"Data for ([\d ,and-]+) are based on date of registration", mnote)
check(found or "registration" not in mnote, f"monthly footnote changed: {mnote}")
registered = set(re.findall(r"\d{4}", found.group(1))) if found else set()
rows = []
for key, v in monthly.items():
    y, mon = key[:4], key[4:]
    rows.append([f"{y}-{MONTHS.index(mon) + 1:02d}", v, "registration" if y in registered else "occurrence"])
rows.sort()
ly, lm = map(int, rows[-1][0].split("-"))
check([r[0] for r in rows] == [f"{y}-{k:02d}" for y in range(FIRST, ly + 1) for k in range(1, 13) if (y, k) <= (ly, lm)], "months missing")
for y in years:
    if y not in registered:
        total = sum(int(r[1]) for r in rows if r[0][:4] == y)
        check(total == int(births[y]), f"{y}: months add up to {total}, the year is {births[y]}")
write("monthly-births.csv", ["month", "births", "counted_by"], rows)
