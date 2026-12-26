The US uses 6% less gasoline than it did before the pandemic. Over the 52 weeks to 18 December 2026 it was 8.7 million barrels a day, against 9.3 million in the year to February 2020. This dataset shows how much gasoline, diesel, jet fuel and other oil products the US uses, every week since February 1991.

## What stands out

- **Gasoline use stopped growing long ago.** It levelled off near 9.4 million barrels a day in 2007, and again from 2016 to 2019.
- **In spring 2020 demand fell by almost half within weeks.** In the week to 3 April it was 5.1 million barrels a day, against 9.7 million three weeks earlier.
- **Jet fuel is back.** Use fell to 0.6 million barrels a day in May 2020. In the four weeks to 24 July 2026 it was 1.9 million, the most in any four weeks since the data begins in 1991.
- **Diesel is lower too**: 3.8 million barrels a day over the last 52 weeks, against 4 million before the pandemic.

## Data

`data/weekly.csv` has one row per week, ending on a Friday, in thousand barrels a day. A barrel is 42 US gallons (159 litres). Use the averages for trends: single weeks jump about.

## Caveats

- **This is oil leaving refineries, pipelines and terminals, not sales at the pump.** The US Energy Information Administration (EIA) calls it "product supplied" and uses it to stand for demand. A holiday or a storm can shift deliveries from one week to the next.
- **Weekly figures are estimates.** The EIA publishes more exact monthly ones about two months later and rarely corrects the weekly ones. The monthly figures show a slightly smaller fall for gasoline: 5% rather than 6%.
- **Gasoline includes the ethanol blended into it.** The way the EIA counts that changed in June 2010, so compare with years before then with care.
- **"Diesel" includes heating oil**, so it rises in cold winters. Some diesel made from plants and waste fat is counted elsewhere, so part of the fall in diesel is a change of fuel.

## Source and licence

US Energy Information Administration, [Weekly Product Supplied](https://www.eia.gov/dnav/pet/pet_cons_wpsup_k_w.htm), figures to 18 December 2026, retrieved 26 December 2026. US government work in the [public domain](https://www.eia.gov/about/copyrights_reuse.php). We gave the columns plain names and worked out the averages.

See also [US gasoline prices](https://datahub.io/core/us-gasoline-prices), [US diesel prices](https://datahub.io/core/us-diesel-prices), [US fuel stocks](https://datahub.io/core/us-fuel-stocks) and [air passengers](https://datahub.io/core/tsa-passenger-numbers).

## Upkeep

Updated weekly: the EIA publishes on Wednesdays, and a job fetches and checks the figures. Figures quoted here and in the chart text are as of 18 December 2026.
