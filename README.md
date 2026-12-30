# EuroLunch Index 🇪🇺

> **Work in progress — research and data collection are underway.**
>
> This repository is an evolving student data-science project. The research methodology and data pipeline are being rebuilt. The current dashboard is still an early prototype and must not be treated as a finished, up-to-date comparison.

The EuroLunch Index explores how the cost of buying lunch at a restaurant compares with preparing a standard lunch at home across European cities. The longer-term aim is to build a transparent, reproducible comparison using traceable price observations and clearly documented assumptions.

## Project scope

- **Geography:** all 27 European Union member states.
- **City comparison:** national capitals.
- **Restaurant lunch:** published weekday lunch prices, collected from restaurant menus and classified by meal format.
- **Home lunch:** a fixed vegetarian rice-and-chickpea bowl, costed from supermarket ingredient prices.
- **Income context:** Eurostat annual net-earnings data, kept separate from city-level food prices.
- **Inflation and currency context:** Eurostat HICP and ECB reference exchange rates where relevant.

This is a descriptive comparison, not a causal study. National wage benchmarks are not city-specific salaries, and the project will not describe hypothetical differences as guaranteed savings.

## Current status

**Status snapshot: 30 December 2026**

| Workstream | Current position |
|---|---|
| Research scope | EU-27 capitals defined |
| Methodology | Initial protocol documented |
| Standard home lunch | Recipe EUROLUNCH-R01 v1.0 defined |
| Restaurant research | 15 preliminary menu leads across six pilot capitals |
| Grocery research | 24 preliminary retailer/product leads; local store and product details still need validation |
| Wage research | Six provisional secondary cross-check values; direct Eurostat extraction still pending |
| Comparable city estimates | Not yet available |
| Rankings and savings calculations | Not yet available |
| Dashboard | Early prototype; not yet connected to the new validated dataset |

The initial restaurant observations are a discovery sample, not a representative sample. They include different formats (single dishes, set menus and multi-course offers), so they are not currently eligible for a like-for-like city comparison. Grocery price leads may be out of stock, store-dependent, or missing package/yield information. They are intentionally kept separate from accepted observations.

**Please do not interpret the existing dashboard numbers as the results of the current research.** The app is still an earlier prototype and will be updated only after the new data and calculations have passed validation.

## Standard home lunch

The current costing standard is one serving of:

- 75 g dry rice
- 100 g cooked and drained chickpeas
- 150 g vegetables (50 g carrot, 50 g tomato and 50 g courgette)
- 10 ml olive oil
- 10 ml lemon juice
- A consistently applied pantry allowance for salt and pepper

The full recipe, substitutions and costing rules are in [research/standard_lunch_recipe.md](research/standard_lunch_recipe.md).

## Repository guide

    .
    ├── streamlit_app.py
    ├── requirements.txt
    ├── data/
    │   └── raw/
    │       ├── restaurant_observations.csv
    │       ├── grocery_observations.csv
    │       ├── ecb_fx_rates.csv
    │       ├── eurostat_net_earnings.csv
    │       └── net_earnings_secondary_crosscheck.csv
    └── research/
        ├── methodology.md
        ├── data_collection_plan.md
        ├── data_dictionary.md
        ├── source_catalog.csv
        ├── source_register.csv
        ├── standard_lunch_recipe.md
        ├── retailer_price_leads.csv
        └── pilot_coverage_report.md

Some data files are templates or preliminary research records. See the pilot coverage report and the notes in each CSV before using any values.

## Methodology and data quality

The research protocol is documented in [research/methodology.md](research/methodology.md). The collection roadmap is in [research/data_collection_plan.md](research/data_collection_plan.md), and variable definitions are in [research/data_dictionary.md](research/data_dictionary.md).

Core principles:

1. Keep raw source observations separate from derived measures.
2. Record the source URL, observation date, currency, product or meal definition, and relevant inclusion notes.
3. Do not treat online national prices as verified local-store prices.
4. Keep promotional prices separate from standard shelf prices.
5. Preserve original local-currency values and document FX conversions.
6. Do not combine different restaurant meal formats without an explicit comparable stratum.
7. Publish estimates and rankings only when the sample and validation criteria are met.
8. State limitations and missing coverage rather than filling gaps with invented or assumed values.

## Run the current prototype

The existing Streamlit app is an early prototype and may still display legacy illustrative values. It is not yet a front end for the new research dataset.

Requirements: Python 3.10+ recommended.

    git clone https://github.com/Nitinydv69/eurolunch-dashboard.git
    cd eurolunch-dashboard
    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    streamlit run streamlit_app.py

On Windows PowerShell, activate the environment with:

    .venv\Scripts\Activate.ps1

## Planned next steps

- Validate complete ingredient baskets against selected local supermarket stores in the six pilot capitals.
- Complete and harmonise the restaurant lunch sample, with meal formats analysed separately where needed.
- Extract and verify the relevant Eurostat net-earnings dimensions directly.
- Expand the validated collection protocol to the remaining EU capitals.
- Build reproducible cleaning, validation and analysis scripts.
- Connect the Streamlit dashboard to the validated data and add tests.

## Contributions and feedback

Feedback on source quality, comparability, data cleaning and methodology is welcome. As this is an active work in progress, file structures, definitions and results may change as the collection protocol is tested.

---

**Disclaimer:** This is an independent educational/research project. It is not an official EU statistical publication, financial advice, or a claim about an individual's actual spending or earnings.
