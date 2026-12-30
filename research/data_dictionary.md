# EuroLunch Data Dictionary

All dates use ISO 8601 (YYYY-MM-DD). Prices are decimal numbers. Currency codes follow ISO 4217. Keep raw source values unchanged; derived values belong in processed files.

## Restaurant observations — data/raw/restaurant_observations.csv

| Field | Definition |
|---|---|
| observation_id | Stable unique observation identifier |
| country_code | ISO 3166-1 alpha-2 code |
| country | Country name |
| capital | Capital city observed |
| restaurant_name | Venue name |
| restaurant_url | Direct official menu/restaurant URL |
| menu_item | Exact menu item or lunch offer |
| meal_type | Standardised meal category |
| price_local | Observed price in local currency |
| currency | ISO 4217 currency code |
| price_eur | Converted price; never overwrites price_local |
| fx_date | ECB reference-rate date |
| fx_rate | Local currency units per EUR |
| vat_service_included | yes / no / unknown |
| observation_date | Date the menu price was observed |
| collector_notes | Portion, exclusions, comparability notes |
| include_primary | Manual quality decision (true/false) |

## Grocery observations — data/raw/grocery_observations.csv

| Field | Definition |
|---|---|
| observation_id | Stable unique observation identifier |
| country_code / country / capital | Geography |
| retailer | Supermarket brand |
| retailer_url | Direct local product listing |
| product_name | Product name and variant |
| recipe_ingredient | Ingredient in the fixed recipe |
| package_size | Package quantity |
| package_unit | g, kg, ml, l, each, etc. |
| package_price_local | Full package price in local currency |
| currency | ISO 4217 currency code |
| recipe_quantity | Quantity required for one lunch |
| recipe_unit | Unit matching the package unit |
| ingredient_cost_local | Derived cost for recipe quantity |
| ingredient_cost_eur | Derived EUR ingredient cost |
| fx_date / fx_rate | ECB conversion metadata |
| observation_date | Date price was observed |
| promotion_flag | Whether a temporary promotion applies |
| collector_notes | Availability, substitutions, quality notes |

## Wage and inflation extracts

Preserve the original Eurostat extract, all selected dimensions, unit, reference year/month, observation flag, extraction timestamp, and source URL. Do not strip flags or silently replace missing values.

## Derived city summary — data/processed/capital_city_lunch_costs.csv

| Field | Definition |
|---|---|
| country_code / country / capital | Geography |
| restaurant_n | Included restaurant observations |
| restaurant_median_eur | Median eligible restaurant price |
| restaurant_q1_eur / restaurant_q3_eur | First and third quartiles |
| grocery_retailer_n | Retailers contributing |
| home_meal_cost_eur | Sum of recipe ingredient costs |
| saving_per_lunch_eur | Restaurant median minus home meal cost |
| wage_reference_year | Eurostat wage year |
| annual_net_earnings_eur | National wage benchmark in EUR |
| coverage_status | Meets / does not meet minimum coverage |
| calculated_at | Timestamp of derived output |
