# Fact sheet (excluded from DataHub sync)

Run `python3 scripts/facts.py` to print these again. Tables downloaded from data.gov.sg on 23 December 2026.

```
Fertility rate: {1960: 5.76, 1972: 3.04, 1975: 2.07, 1976: 2.11, 1977: 1.82, 1986: 1.43, 1987: 1.62, 1988: 1.96, 2002: 1.37, 2003: 1.27, 2010: 1.15, 2015: 1.24, 2024: 0.97, 2025: 0.87} | lowest three [(0.87, 2025), (0.97, 2023), (0.97, 2024)]
Years below 2.1: [1975, 1977, 1978] ... at or above 2.1 last in 1976
1960-1977 fall: 68% | 1960-2025: 85% | 2025 against 1988: 44%
Births: most [(59930, 1961), (61775, 1960)] fewest [(29864, 2025), (33541, 2023), (33703, 2024)] | 2025 is 48% of 1960, -11.4% on the year before
Highest births since 1970: [(50225, 1993), (51142, 1990), (52957, 1988)]
Dragon year 1964: births 59530, 58217, 55725 | rate 5.16, 4.97, 4.66 | on year before -2.2%
Dragon year 1976: births 39948, 42783, 38364 | rate 2.07, 2.11, 1.82 | on year before +7.1%
Dragon year 1988: births 43616, 52957, 47669 | rate 1.62, 1.96, 1.75 | on year before +21.4%
Dragon year 2000: births 43336, 46997, 41451 | rate 1.47, 1.6, 1.41 | on year before +8.4%
Dragon year 2012: births 39654, 42663, 39720 | rate 1.2, 1.29, 1.19 | on year before +7.6%
Dragon year 2024: births 33541, 33703, 29864 | rate 0.97, 0.97, 0.87 | on year before +0.5%
By age 1960 {'15-19': 69.6, '20-24': 250.5, '25-29': 323.9, '30-34': 259.7, '35-39': 176.7, '40-44': 70.7}
By age 1980 {'15-19': 12.7, '20-24': 84.9, '25-29': 144.5, '30-34': 87.8, '35-39': 28.0, '40-44': 5.8, '45-49': 0.5}
By age 2000 {'15-19': 8.8, '20-24': 42.2, '25-29': 110.1, '30-34': 107.9, '35-39': 43.3, '40-44': 7.6, '45-49': 0.2}
By age 2024 {'15-19': 2.3, '20-24': 9.8, '25-29': 42.6, '30-34': 79.3, '35-39': 50.0, '40-44': 10.2, '45-49': 0.7}
By age 2025 {'15-19': 1.3, '20-24': 8.7, '25-29': 38.1, '30-34': 69.7, '35-39': 46.0, '40-44': 9.5, '45-49': 0.5}
40-44 above 20-24 in: [2024, 2025] | 30-34 the highest group since 2002
Median age at first birth, resident mothers: {1990: '27.5', 2000: '28.7', 2015: '30.7', 2024: '32', 2025: '32.2'} | highest [('31.7', 2023), ('32', 2024), ('32.2', 2025)]
Resident / citizen / all births: {1980: ('40100', '39600', '41217', '97.3%'), 2025: ('27393', '26071', '29864', '91.7%')}
By ethnic group: {1960: {'Chinese': '5.62', 'Malays': '6.42', 'Indians': '7.37'}, 1980: {'Chinese': '1.73', 'Malays': '2.2', 'Indians': '2.03'}, 2024: {'Chinese': '0.83', 'Malays': '1.58', 'Indians': '0.91'}, 2025: {'Chinese': '0.7', 'Malays': '1.53', 'Indians': '0.92'}}
Months: 801 {'month': '1960-01', 'births': '4981', 'counted_by': 'occurrence'} {'month': '2026-09', 'births': '2467', 'counted_by': 'registration'} | most (5761, '1963-10')
Jan-Sep 2025: 22412 {'occurrence'}
Jan-Sep 2026: 21044 {'registration'}
```

Who is covered: SingStat's footnote to the rates in table M810091 (https://tablebuilder.singstat.gov.sg/table/TS/M810091) reads "Data prior to 1980 pertain to total population. Data from 1980 onwards pertain to resident population (i.e. Singapore citizens and permanent residents)." Resident births: "births with at least one parent who is a Singapore citizen or permanent resident. Data for 1980-1985 are estimated." Annual counts: "based on date of occurrence". Monthly table M810051: "Data for 2026 are based on date of registration, while data for years prior to 2026 are based on date of occurrence." Months add up to the yearly figure in all 66 years.

Provisional or not: the minister's speech of 26 February 2026 called 0.87 preliminary. M810091 was updated on 3 June 2026 and none of its notes mention preliminary figures. Population Trends 2026 (https://www.singstat.gov.sg/publication-resources/population-trends-2026) gives the same 0.87, 29,864 and 27,393; its one "preliminary" note is on life expectancy.

Policy dates: National Library Board, BiblioAsia, October-December 2022: "stop at two" began in 1972; replaced in 1987 by "Have three or more, if you can afford it".

Dragon years: Agarwal, Qian, Sing and Tan (working paper, 2018 AEA meeting) find Chinese births up 9.3% on average in Dragon years, 1960-2007. SingStat marks the Dragon years in its own chart in Population Trends 2026. A Dragon year starts in late January or February, so it doesn't match the calendar year exactly. 1964 was a Dragon year with no rise.

Terms: Singapore Open Data Licence 1.0 (https://data.gov.sg/open-data-licence), the licence of data.gov.sg. SingStat's own terms, clause 11 (https://www.singstat.gov.sg/terms-of-use), point to the same licence: "Use of Datasets made available through the Services is subject to the terms of the Singapore Open Data Licence as amended from time to time".

Comparison rates for 2025: England and Wales 1.39 (datasets/england-wales-births), South Korea 0.80 (datasets/korea-monthly-births). "One of the lowest in the world" is not used: no official source found.

Source files: the three data.gov.sg tables are SingStat's M810091, M810051 and M810741. On 23 December 2026 the CSVs built from them were byte for byte the same as those built from SingStat Table Builder's own files. data.gov.sg leaves out SingStat's row footnotes, so the build can't check the 1980 change of coverage; it is fixed in scripts/build.py. SingStat's site refused a scripted download (HTTP 403), so no script reads it.
