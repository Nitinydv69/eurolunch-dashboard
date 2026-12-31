# EuroLunch Index

**A work-in-progress data product exploring the cost of everyday workday lunches across Europe.**

EuroLunch compares a configurable restaurant lunch with a home-prepared alternative and estimates the resulting savings over an assumed working year. The current Streamlit app is an interactive prototype, not a completed EU27 research dataset.

## Current prototype

- Seven country records are currently hardcoded in `streamlit_app.py`.
- Users can adjust meal prices and the number of home-prepared lunches per week.
- The dashboard calculates daily, monthly and annual savings and expresses annual savings as a share of the selected country's entered net salary benchmark.
- It includes country comparison charts, a downloadable comparison table and a presentation/press-release view.

## Important scope and data caveats

- The current prototype does **not** cover all 27 EU member states. It includes France, Germany, Italy, Spain, the Netherlands, the United Kingdom and Switzerland.
- The country values are embedded directly in the application. The source notes currently point to broad reference websites rather than a reproducible, dated source record for every value.
- The United Kingdom and Switzerland are not EU member states; they are retained as comparison countries in this prototype.
- The 44-week / 220-workday convention is a modelling assumption, not a country-specific calendar.
- The press-release figures and equivalence examples are illustrative outputs based on the hardcoded assumptions, not independently verified official statistics.
- Salary and meal-price definitions need to be harmonised before making cross-country conclusions.

## Planned direction

The next iteration is intended to:

1. Cover the **EU27**, with each country's capital city as the geographic comparison point.
2. Build a source register with the indicator, value, unit, reference period, geography, source URL, access date and transformation notes.
3. Separate raw observations, harmonised data and derived metrics.
4. Document assumptions for working days, meal composition, salary definitions and currency conversion.
5. Add data-quality checks and reproducible collection scripts.
6. Keep the dashboard transparent about missing, estimated and non-comparable observations.

## Run locally

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Technology

Python · Pandas · Streamlit

---

*Developed by Nitin Yadav. This project is actively evolving; the current dashboard should be treated as a prototype while the data collection and validation methodology is being built.*
