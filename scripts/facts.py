"""Print the exact values behind the README, charts and promotion claims.    python3 scripts/facts.py"""
import csv, pathlib
D = pathlib.Path(__file__).resolve().parent.parent / "data"
load = lambda n: list(csv.DictReader(open(D / n, encoding="utf-8")))
r = {int(x["year"]): x for x in load("births-and-fertility.csv")}
t = {y: float(x["total_fertility_rate"]) for y, x in r.items()}
b = {y: int(x["births"]) for y, x in r.items()}
last = max(t)
print("Fertility rate:", {y: t[y] for y in (1960, 1972, 1975, 1976, 1977, 1986, 1987, 1988, 2002, 2003, 2010, 2015, 2024, last)}, "| lowest three", sorted((v, y) for y, v in t.items())[:3])
print("Years below 2.1:", [y for y in t if t[y] < 2.1][:3], "... at or above 2.1 last in", max(y for y in t if t[y] >= 2.1))
print(f"1960-1977 fall: {100 * (1 - t[1977] / t[1960]):.0f}% | 1960-{last}: {100 * (1 - t[last] / t[1960]):.0f}% | {last} against 1988: {100 * t[last] / t[1988]:.0f}%")
print("Births: most", sorted((v, y) for y, v in b.items())[-2:], "fewest", sorted((v, y) for y, v in b.items())[:3], f"| {last} is {100 * b[last] / b[1960]:.0f}% of 1960, {100 * (b[last] / b[last - 1] - 1):.1f}% on the year before")
print("Highest births since 1970:", sorted((v, y) for y, v in b.items() if y >= 1970)[-3:])
for y in range(1964, last + 1, 12):
    print(f"Dragon year {y}: births {b[y-1]}, {b[y]}, {b.get(y+1)} | rate {t[y-1]}, {t[y]}, {t.get(y+1)} | on year before {100 * (b[y] / b[y-1] - 1):+.1f}%")
a = {(int(x["year"]), x["age_group"]): float(x["births_per_1000_women"]) for x in load("fertility-by-age.csv")}
for y in (1960, 1980, 2000, 2024, last):
    print("By age", y, {g: v for (yy, g), v in a.items() if yy == y})
print("40-44 above 20-24 in:", [y for y in t if a[y, "40-44"] > a[y, "20-24"]], "| 30-34 the highest group since",
      min(y for y in t if all(max((v, g) for (q, g), v in a.items() if q == z)[1] == "30-34" for z in range(y, last + 1))))
print("Median age at first birth, resident mothers:", {y: r[y]["median_age_first_birth"] for y in (1990, 2000, 2015, 2024, last)}, "| highest", sorted((x["median_age_first_birth"], y) for y, x in r.items())[-3:])
print("Resident / citizen / all births:", {y: (r[y]["resident_births"], r[y]["citizen_births"], r[y]["births"], f"{100 * int(r[y]['resident_births']) / b[y]:.1f}%") for y in (1980, last)})
e = {(int(x["year"]), x["ethnic_group"]): x["total_fertility_rate"] for x in load("fertility-by-ethnic-group.csv")}
print("By ethnic group:", {y: {g: v for (q, g), v in e.items() if q == y} for y in (1960, 1980, 2024, last)})
m = load("monthly-births.csv")
print("Months:", len(m), m[0], m[-1], "| most", max((int(x["births"]), x["month"]) for x in m))
for y in (last, last + 1):
    print(f"Jan-Sep {y}:", sum(int(x["births"]) for x in m if x["month"][:4] == str(y) and int(x["month"][5:]) <= 9), {x["counted_by"] for x in m if x["month"][:4] == str(y)})
