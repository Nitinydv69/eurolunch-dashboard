# EuroLunch Index — Data Methodology

**Status:** Research protocol; no new city-level meal prices have been collected yet.  
**Scope:** EU-27 member states, using each country's capital city for meal-price observations.  
**Research snapshot date:** 2026-12-30.

## 1. Research question

How does the estimated cost of a comparable weekday lunch purchased from a restaurant differ from the cost of preparing a comparable lunch at home in each EU-27 capital?

The analysis estimates a *potential meal-cost difference*. It does not estimate an individual's realised savings, tax benefit, wage increase, or causal effect on household finances.

## 2. Geographic scope

The price comparison uses the 27 EU member states and their national capitals. City-level meal prices will be collected in the capital only. Wage context will be national, not capital-city-specific, and will be labelled accordingly.

The EU-27 coverage is: Austria (Vienna), Belgium (Brussels), Bulgaria (Sofia), Croatia (Zagreb), Cyprus (Nicosia), Czechia (Prague), Denmark (Copenhagen), Estonia (Tallinn), Finland (Helsinki), France (Paris), Germany (Berlin), Greece (Athens), Hungary (Budapest), Ireland (Dublin), Italy (Rome), Latvia (Riga), Lithuania (Vilnius), Luxembourg (Luxembourg City), Malta (Valletta), Netherlands (Amsterdam), Poland (Warsaw), Portugal (Lisbon), Romania (Bucharest), Slovakia (Bratislava), Slovenia (Ljubljana), Spain (Madrid), and Sweden (Stockholm).

## 3. Measures and definitions

### 3.1 Restaurant lunch price

Target measure: price in local currency for one adult's ordinary weekday lunch at a sit-down, non-premium restaurant.

Collection hierarchy:
1. Published restaurant menus with an identifiable lunch/main-meal price, collected from restaurant websites or official menu pages.
2. Where published menus are sparse, a clearly identified city-level benchmark from a documented price database may be used as a secondary source.
3. Do not mix a full set-menu price in one city with a single main-course price in another without flagging the difference.

For each capital, aim for at least 5 independent restaurant observations, preferably 8–10. Record restaurant name, URL, observation date, menu item/meal definition, price, currency, and whether service/tax is included. Report the median and interquartile range. If fewer than 5 observations are available, mark the city as low coverage and do not silently impute a value.

### 3.2 Home-prepared lunch cost

Use one standardised recipe/basket for one adult lunch. Fix ingredient quantities, edible portions, and recipe assumptions before collecting prices. Collect matching product prices from at least 2 supermarket retailers serving each capital, where possible.

Record product name, package size, package price, currency, retailer, URL, observation date, and recipe quantity used. Convert package prices to ingredient cost using the required recipe quantity. Include a documented allowance for pantry staples only if it is applied consistently. Exclude labour, energy, equipment, food waste, and bulk-purchase benefits from the base estimate; discuss them as limitations.

The meal should be nutritionally ordinary and practical, not described as nutritionally balanced unless a separate nutrition analysis supports that claim.

### 3.3 Salary context

Use Eurostat annual net earnings dataset **earn_nt_net**, selecting the case for a single person without children earning 100% of average earnings, net earnings, currency = euro, annual frequency, and the latest complete common year available for all EU-27 countries. At the protocol date, the dataset covers 2000–2025 and was updated on 10 November 2026; verify the selected dimension values and country coverage at extraction time.

This is a national modelled wage benchmark, not a city salary survey and not an estimate of every worker's take-home pay. Preserve the reference year and Eurostat flags. If any country-year is missing, report it as missing rather than substituting a different household type without disclosure.

Eurostat describes net earnings as pay after income tax and employee social-security contributions, with family allowances added where relevant. Check the detailed dataset dimensions before extraction.

### 3.4 Inflation and time alignment

Use the current Eurostat monthly HICP dataset **prc_hicp_minr** in the ECOICOP version 2 folder (prc_hicp_ecoicop2), selecting the food and non-alcoholic beverages aggregate and the closest available restaurants-related aggregate. The older ECOICOP version 1 monthly series, including prc_hicp_midx, is archived and should not be used for new updates. With the 2026 release, Eurostat re-referenced HICP indices to 2025=100 and adopted ECOICOP version 2.

Use HICP only as an inflation/context series. It is not a direct city-level price quote and must not be used to manufacture a capital-city meal price. Store the reference month, classification version, and index base. Prefer the latest common month available for all EU-27 countries.

### 3.5 Currency conversion

Preserve every raw price in its original currency. Convert to EUR using the European Central Bank reference rate for the observation date, or the nearest preceding business day if the observation date is not a business day. Record the FX date, rate, source, and converted value. Never overwrite the original local-currency observation.

## 4. Core calculations

For capital city c:

- Restaurant lunch benchmark = median of eligible restaurant lunch observations.
- Home-prepared lunch benchmark = sum of ingredient costs for the fixed recipe.
- Potential saving per lunch = restaurant benchmark − home-prepared benchmark.

Scenario calculations may show 1–5 home-prepared lunches per week and a user-selected number of working weeks. They must be labelled scenarios, not observed annual savings.

If a salary comparison is shown:

- Annual scenario saving = saving per lunch × assumed lunches prepared at home per year.
- Salary share = annual scenario saving ÷ annual national net earnings × 100.

Do not describe this ratio as a tax-free raise or a guaranteed percentage increase in take-home pay. It is a modelled comparison between a hypothetical spending difference and a national wage benchmark.

## 5. Data quality and inclusion rules

- Every price observation must have a source URL and collection date.
- Retain raw observations; never replace them with a calculated median.
- Standardise meal definitions before comparing cities.
- Exclude delivery-only prices, promotions, loyalty-card-only prices, alcohol, tips, and delivery fees from the base restaurant measure.
- Record VAT/service inclusion where stated; flag unknown treatment.
- Record retailer membership/discount conditions and exclude conditional discounts from the base price.
- Flag missing, stale, outlier, and low-coverage observations.
- Do not impute missing capital-city data in the primary comparison.
- Keep a source register and a data dictionary with every release.

## 6. Primary sources

- Eurostat annual net earnings, dataset **earn_nt_net**: https://ec.europa.eu/eurostat/databrowser/view/earn_nt_net/default/table
- Eurostat annual net earnings for a full-time single worker without children at average wage, dataset **earn_nt_netft** (use as a cross-check only after verifying its unit; published comparisons may be in purchasing power standards rather than nominal EUR): https://ec.europa.eu/eurostat/databrowser/product/view/EARN_NT_NETFT
- Eurostat HICP current datasets and classification notes (ECOICOP version 2): https://ec.europa.eu/eurostat/web/hicp/information-data
- Eurostat HICP current monthly indices under ECOICOP version 2, dataset **prc_hicp_minr**: https://ec.europa.eu/eurostat/databrowser/product/view/prc_hicp_minr
- Eurostat HICP metadata: https://ec.europa.eu/eurostat/cache/metadata/en/prc_hicp_esms.htm
- European Central Bank reference exchange rates: https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html

## 7. Secondary / optional sources

- Numbeo city restaurant-price data may be used as a secondary benchmark only when the exact measure, methodology, city coverage, update date, and access/licensing terms are documented. Its Restaurant Prices API uses published online menus and reports items only when at least 13 restaurants list them; this API is paid. Its traditional cost-of-living data includes crowdsourced contributions and should be labelled accordingly.
- Official supermarket online stores and retailer price pages are preferred for ingredient prices. Retailer selection and coverage must be documented city by city.

## 8. Interpretation and limitations

This is a cross-sectional descriptive comparison, not a causal study. Capital-city restaurant prices are compared with national wage benchmarks, so geography differs by design. Retailer availability, meal portions, eating-out formats, taxes, service charges, promotions, and household cooking practices vary. The home meal is a modelled recipe cost, not a representative household survey.

Publish sample sizes, dispersion, collection dates, and missingness alongside every city estimate. Avoid league tables where coverage or meal definitions are not sufficiently comparable.
