At 2025's birth rates, a woman in Singapore would have 0.87 children on average. In 1960 it was 5.8, counting everyone in the country and not only citizens and permanent residents. Just under 30,000 babies were born in 2025, fewer than in any other year since 1960. This dataset has births for every year and month since 1960, with fertility rates by age and ethnic group.

Updated monthly, when new figures are out (see Upkeep).

## What stands out

- **The rate has been below replacement level since 1977.** That is about 2.1 children per woman, enough to keep a population steady without migration.
- **Most of the fall came early.** The rate dropped from 5.8 to 1.8 between 1960 and 1977. The government [set up a family planning board](https://biblioasia.nlb.gov.sg/vol-18/issue-3/oct-dec-2022/family-planning-singapore/) in 1966, when the rate was 4.5. Its "Stop at Two" campaign began in 1972, when the rate was 3.0. In 1987 the slogan became "Have three or more, if you can afford it". The rate that year was 1.6.
- **Births rose in each of the last five Dragon years, though barely in 2024.** Many Chinese parents [prefer to have a child in the zodiac's Dragon year](https://www.aeaweb.org/conference/2018/preliminary/paper/RG5a4EbD). The rise was 21% in 1988, about 8% in 2000 and in 2012, and only 0.5% in 2024. Births had already gone up 14% in 1987, and in the Dragon year of 1964 they fell.
- **Mothers are older.** The median age at first birth, for citizens and permanent residents, was 32 in 2025, against 27.5 in 1990. Until 2001 birth rates were highest among women aged 25 to 29. Since 2002 it has been those aged 30 to 34. In 2024, for the first time in these figures, women in their early 40s had a higher birth rate than women in their early 20s.
- **Lower than England and Wales, a little higher than South Korea.** The 2025 rate was [1.39 in England and Wales](https://datahub.io/core/england-wales-births) and [0.80 in South Korea](https://datahub.io/core/korea-monthly-births).

## Data

- `data/births-and-fertility.csv`: one row per year since 1960 with births, the fertility rate and the median age of mothers at their first birth.
- `data/fertility-by-age.csv`: births per 1,000 women in each five-year age group, by year.
- `data/fertility-by-ethnic-group.csv`: the fertility rate for Chinese, Malays and Indians, by year. The names are SingStat's.
- `data/monthly-births.csv`: all births by month, January 1960 to September 2026.

## Caveats

- **The rates change who they cover in 1980.** Up to 1979 they cover everyone in Singapore; from 1980 only citizens and permanent residents. Small changes between 1979 and 1980 may come from the switch.
- **Three counts of births.** The headline count is every baby born in Singapore. About 92% of those in 2025 had at least one parent who was a citizen or permanent resident, and 87% at least one citizen. SingStat estimated the resident count for 1980 to 1985.
- **Months in 2026 are counted differently.** They go by when a birth was registered. Earlier months and all the yearly figures go by when the baby was born, so don't compare 2026 closely with 2025.
- **2025 is no longer marked as preliminary.** It [was in February 2026](https://www.population.gov.sg/speech-by-minister-indranee-rajah-on-population-at-the-committee-of-supply-debate-2026/), but SingStat has updated the table since, and its notes don't call any year preliminary.
- **The fertility rate is not a count of real families.** It adds up one year's birth rates at every age.

## Source and licence

Source: Singapore Department of Statistics (SingStat), downloaded on 23 December 2026 from data.gov.sg, the government's open-data portal: [Births And Fertility Rates](https://data.gov.sg/datasets/d_e39eeaeadb571c0d0725ef1eec48d166/view), [Live-Births By Sex And Ethnic Group](https://data.gov.sg/datasets/d_74bb972253e5501fbf87450ffdb1c7f6/view) and [Median Age Of Mothers At First Birth](https://data.gov.sg/datasets/d_d032130d8b6425287566bd439f13d21c/view). The notes on who the rates cover and on estimates are on [SingStat's own page for the yearly table](https://tablebuilder.singstat.gov.sg/table/TS/M810091).

Contains information from these three tables accessed on 23 December 2026 from the Singapore Department of Statistics, which is made available under the terms of the [Singapore Open Data Licence version 1.0](https://data.gov.sg/open-data-licence). It allows free use, including commercial use, and asks for "a conspicuous notice acknowledging the source of the datasets". DataHub's own layout and documentation are offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/singapore-births/blob/main/.github/workflows/update.yml) downloads the tables from data.gov.sg on the 24th of each month. The first figure for a new year, published each February, is preliminary. The build stops if a row, year or month is missing, or the months don't add up to the year. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
