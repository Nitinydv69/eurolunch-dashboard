# EuroLunch — EU-27 Capital-City Data Collection Plan

**Protocol date:** 2026-12-30  
**Geography:** 27 EU capitals  
**Current stage:** Source and collection design; observations not yet collected.

## Work packages

### WP1 — Lock definitions
- Freeze the standard lunch definition and the single-serving home-lunch recipe before collection. The pilot uses [standard_lunch_recipe.md](standard_lunch_recipe.md), recipe ID EUROLUNCH-R01 v1.0: 75 g dry rice, 100 g cooked/drained chickpeas, 150 g mixed vegetables, 10 ml olive oil, 10 ml lemon juice, and a consistent pantry allowance.
- Define exclusions: delivery, discounts, alcohol, tips, premium restaurants, and bundled offers that cannot be separated.
- Create a versioned data dictionary and observation schema.

### WP2 — Restaurant prices
- Collect menu observations from official restaurant websites and published menus.
- Target 5–10 restaurants per capital; minimum 5 for a city median in the main comparison.
- Capture the same meal class: a normal sit-down lunch/main-meal option, not fine dining.
- Record local-currency price, restaurant, menu item, URL, observation date, tax/service notes, and inclusion decision.
- Use city benchmark databases only as secondary evidence, with their methodology and coverage disclosed.
- Summarise with median, IQR, sample count, minimum, and maximum.

### WP3 — Home meal ingredient prices
- Use the fixed one-person recipe in [standard_lunch_recipe.md](standard_lunch_recipe.md). Record the same ingredient quantities and product forms in each capital; document any substitution.
- Select at least 2 mainstream supermarket retailers per capital where online prices are publicly accessible.
- Capture product/package price and package size; calculate recipe cost from unit prices.
- Prefer standard, non-promotional prices. Record promotions separately.
- If a retailer blocks public access or does not show a local price, record unavailable and select another documented retailer rather than scraping around access controls.

### WP4 — National wage context
- Download Eurostat dataset earn_nt_net. Its current published data coverage is 2000–2025 (last update 10 November 2026). The default table view may select a different earnings case and PPS, so explicitly set currency = EUR, earnings structure = net earnings, earnings case = single person without children at 100% of average earnings, and annual frequency. Confirm the latest common year and EU-27 coverage from the downloaded extract; do not assume the default view is the desired profile.
- Preserve Eurostat flags and metadata. Cross-check a sample against OECD Taxing Wages where the country is covered. Dataset earn_nt_netft is a useful full-time single-worker cross-check, but Eurostat's published comparison is in purchasing power standards (PPS), so do not treat it as nominal EUR. Treat earn_nt_netft cautiously: verify its unit, since published comparisons may use purchasing power standards rather than nominal EUR.
- Label this as a national modelled wage benchmark, not a capital-city salary.

### WP5 — Inflation and FX
- Download current monthly HICP dataset prc_hicp_minr in the ECOICOP version 2 folder for food and non-alcoholic beverages and the closest restaurants-related consumption category for all EU-27 countries. The older ECOICOP version 1 series is archived.
- Use it to contextualise price changes and identify the common latest month, not to infer absolute city prices.
- Convert local-currency prices to EUR using ECB reference rates aligned to the collection date; retain local-currency values and FX metadata.

### WP6 — Quality assurance
- Validate required fields, positive prices, currency codes, URLs, dates, duplicates, and unit conversions.
- Flag restaurant sample sizes below 5, stale observations, unusual price ranges, and missing retailer coverage.
- Review meal comparability manually before calculating city medians.
- Produce a coverage report before any rankings are displayed.

### WP7 — Analysis and publication
- Calculate restaurant median and IQR, home recipe cost, and potential saving per lunch.
- Provide scenario controls for lunches prepared per week and working weeks per year.
- Keep wage comparisons optional and clearly separated from city price comparisons.
- Generate dashboard metrics, charts, presentation slides, and press release text from the same processed dataset and calculation functions.

## Proposed collection sequence

1. Pilot: Paris, Rome, Berlin, Madrid, Amsterdam, and Warsaw.
2. Review the pilot for meal comparability, retailer coverage, data availability, and collection effort.
3. Refine the protocol once, document any changes, then collect the remaining 21 capitals.
4. Freeze a dated dataset release and run the complete validation suite.
5. Publish only cities meeting the predeclared coverage threshold; show missingness transparently.

## Deliverables

- `data/raw/restaurant_observations.csv`
- `data/raw/grocery_observations.csv`
- `data/raw/ecb_fx_rates.csv`
- `data/raw/eurostat_net_earnings.csv`
- `data/raw/eurostat_hicp.csv`
- `data/processed/capital_city_lunch_costs.csv`
- `research/source_register.csv`
- `research/data_dictionary.md`
- `research/methodology.md`
- `research/coverage_report.md`

## Stop/go criteria

Do not publish an EU-27 ranking until:
- Every included capital has at least 5 eligible restaurant observations.
- Every included capital has the fixed recipe cost from at least 2 retailers, or a clearly documented exception.
- The salary benchmark has a common reference year and comparable Eurostat definition.
- FX conversions, missing values, and source dates have been validated.
- The final report distinguishes observed data from scenario assumptions.
