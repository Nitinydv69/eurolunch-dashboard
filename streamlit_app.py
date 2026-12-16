import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="EuroLunch Index — France & Europe Lunch Savings Platform",
    page_icon="🍽️",
    layout="wide",
)

WORK_WEEKS = 44  # 220 working days/year at 5 days/week

COUNTRIES = [
    {"id": "FR", "country": "🇫🇷 France", "name": "France", "eat_out": 15.80, "home": 3.75, "net_salary": 2750},
    {"id": "CH", "country": "🇨🇭 Switzerland", "name": "Switzerland", "eat_out": 26.70, "home": 5.80, "net_salary": 6200},
    {"id": "NL", "country": "🇳🇱 Netherlands", "name": "Netherlands", "eat_out": 19.80, "home": 4.10, "net_salary": 3720},
    {"id": "UK", "country": "🇬🇧 United Kingdom", "name": "United Kingdom", "eat_out": 19.00, "home": 3.90, "net_salary": 3550},
    {"id": "IT", "country": "🇮🇹 Italy", "name": "Italy", "eat_out": 17.85, "home": 3.65, "net_salary": 1825},
    {"id": "ES", "country": "🇪🇸 Spain", "name": "Spain", "eat_out": 14.85, "home": 3.40, "net_salary": 2025},
    {"id": "DE", "country": "🇩🇪 Germany", "name": "Germany", "eat_out": 14.90, "home": 3.55, "net_salary": 3050},
]

FRANCE_PRESETS = {
    "Casual Bistro / Menu du Jour (€15.80)": 15.80,
    "Boulangerie Formule / Quick (€8.50)": 8.50,
    "Paris Business District (€22.00)": 22.00,
}

PRESS_RELEASE_TEXT = """FOR IMMEDIATE RELEASE · PARIS · DECEMBER 2026

One Month Stolen by Paris: How France’s Daily Lunch Habit Quietly Costs Workers €2,651 a Year

New 7-country EuroLunch study finds swapping the daily bistro for a homemade lunch hands French workers an 8% tax-free raise—reclaiming nearly a full month of take-home pay—while Italy and Spain see the sharpest salary impact across Europe.

PARIS — A new seven-country analysis from the EuroLunch Index reveals that French employees who swap a daily casual restaurant lunch for a home-prepared meal can save €2,651 per year (€220.92 per month)—equivalent to 8.0% of the average French net monthly salary (€2,750), or nearly an entire extra month of take-home pay every year.

Drawing on 2025–2026 European restaurant, grocery, and net-wage benchmarks across France, Germany, the United Kingdom, Spain, Italy, the Netherlands, and Switzerland, the study compares the financial impact of everyday midday dining choices over a standard 220-day working year.

France: A €12.05 Daily Gap Between Bistro and Lunchbox
In France, a casual sit-down lunch or menu du jour averages €15.80, compared with €3.75 for a balanced home-prepared meal sourced from local supermarkets and bakeries—a daily saving of €12.05. Even workers who opt for a quicker formule boulangerie (€8.50) still save €4.75 per day, or €1,045 annually, by bringing lunch from home.

Crucially, workers do not need an all-or-nothing approach to feel the benefit: bringing lunch just three days a week saves the average French employee €1,591 per year while leaving two days for social dining with colleagues.

Europe's Divide: Raw Euro Savings vs. Salary Impact
- Raw Euro Leaders: Switzerland tops the continent in absolute savings at €4,598/year (€20.90/day), followed by the Netherlands (€3,454/year) and the United Kingdom (€3,322/year). France ranks fifth at €2,651/year, ahead of Spain (€2,519) and Germany (€2,497).
- Financial Wellness & Salary Impact Leaders: When measured against average net take-home pay, the biggest proportional winners are in Southern Europe and France. In Italy, where casual restaurant lunches average €17.85 against an average net salary of €1,825/month, packing lunch saves 14.3% of annual net income (€3,124/year). Spain follows at 10.4% (€2,519/year), with France third at 8.0%. By contrast, higher net wages in Switzerland (6.2%) and Germany (6.8%) cushion the relative impact of eating out.

Everyday Choices and Financial Wellness
"Lunch is one of the few recurring expenses workers control every single day," the report notes. "In countries where restaurant prices have outpaced wage growth, shifting even a few midday meals per week from the bistro to the kitchen acts like an immediate, tax-free raise—freeing up €1,500 to €3,000 a year for savings, travel, or household resilience."

About the EuroLunch Index: Models 2025–2026 European dining costs, grocery benchmarks, and average net monthly salaries across 220 annual working days (44 working weeks × 5 days).
"""


def build_df(days_per_week: int = 5) -> pd.DataFrame:
    workdays = WORK_WEEKS * days_per_week
    rows = []
    for c in COUNTRIES:
        daily_saving = max(0.0, c["eat_out"] - c["home"])
        annual_out = c["eat_out"] * workdays
        annual_home = c["home"] * workdays
        annual_saving = daily_saving * workdays
        monthly_saving = annual_saving / 12.0
        salary_pct = (annual_saving / (c["net_salary"] * 12.0)) * 100.0
        rows.append(
            {
                "Country": c["country"],
                "Name": c["name"],
                "Eat Out (€)": round(c["eat_out"], 2),
                "Home-Prep (€)": round(c["home"], 2),
                "Daily Saving (€)": round(daily_saving, 2),
                "Spent Out / yr (€)": round(annual_out, 0),
                "Spent Home / yr (€)": round(annual_home, 0),
                "Monthly Saving (€)": round(monthly_saving, 2),
                "Annual Saving (€)": round(annual_saving, 0),
                "Avg Net Salary / mo (€)": c["net_salary"],
                "% of Net Salary": round(salary_pct, 1),
            }
        )
    return pd.DataFrame(rows)


st.title("🍽️ EuroLunch Index — Lunch Savings & Salary Impact Platform")
st.caption("Workshop Deliverables · 01 Data Platform / Dashboard & 02 Press Release / Presentation (2025–2026 European Benchmarks)")

tab_dash, tab_press = st.tabs(["📊 01 · Data Platform & Dashboard", "📰 02 · Press Release & Presentation"])

# ==================== TAB 1: DASHBOARD ====================
with tab_dash:
    st.subheader("🇫🇷 France Spotlight & Interactive Savings Simulator")

    col_ctrl1, col_ctrl2, col_ctrl3, col_ctrl4 = st.columns([1.2, 1.4, 1.2, 1.2])
    country_names = [c["country"] for c in COUNTRIES]
    with col_ctrl1:
        selected_label = st.selectbox("Focus Country", country_names, index=0)
    selected_country = next(c for c in COUNTRIES if c["country"] == selected_label)

    with col_ctrl2:
        if selected_country["id"] == "FR":
            preset_label = st.selectbox("France Dining Style", list(FRANCE_PRESETS.keys()), index=0)
            default_eat_out = FRANCE_PRESETS[preset_label]
        else:
            st.selectbox("Dining Style", ["Standard Casual Restaurant"], disabled=True)
            default_eat_out = selected_country["eat_out"]

    with col_ctrl3:
        days_per_week = st.slider("Home-Prepared Days / Week", min_value=1, max_value=5, value=5)

    with col_ctrl4:
        eat_out_price = st.number_input(
            "Eat Out (€/meal)", min_value=1.0, max_value=60.0, value=float(default_eat_out), step=0.10
        )
        home_price = st.number_input(
            "Home-Prepared (€/meal)", min_value=0.5, max_value=30.0, value=float(selected_country["home"]), step=0.10
        )

    workdays = WORK_WEEKS * days_per_week
    daily_saving = max(0.0, eat_out_price - home_price)
    annual_saving = daily_saving * workdays
    monthly_saving = annual_saving / 12.0
    salary_pct = (annual_saving / (selected_country["net_salary"] * 12.0)) * 100.0

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Daily Savings", f"€{daily_saving:,.2f}", f"€{eat_out_price:.2f} out vs €{home_price:.2f} home")
    k2.metric("Monthly Savings", f"€{monthly_saving:,.2f}", f"Avg across 12 mos ({workdays} workdays/yr)")
    k3.metric("Annual Savings", f"€{annual_saving:,.0f}", f"{days_per_week} days/wk · {WORK_WEEKS} weeks")
    k4.metric("Share of Net Salary", f"{salary_pct:.1f}%", f"vs €{selected_country['net_salary']:,}/mo net")

    st.divider()
    st.markdown(f"### 💡 What Could **€{annual_saving:,.0f}/year** in {selected_country['name']} Fund?")
    eq1, eq2, eq3, eq4 = st.columns(4)
    eq1.info(f"🚄 **{int(annual_saving // 95)} weekend trips**\n\nHigh-speed rail (TGV / Eurostar) getaways (~€95 avg)")
    eq2.info(f"🛒 **{annual_saving / 320:.1f} months**\n\nOf average single-adult European groceries (~€320/mo)")
    eq3.info(f"☕ **{int(annual_saving // 2.80):,} espressos**\n\nAt a local café (€2.80 each)")
    eq4.info(f"📈 **€{annual_saving * 13.8:,.0f}**\n\n10-year value if invested annually at 7% return")

    st.divider()
    df_base = build_df(days_per_week=5)

    ch1, ch2 = st.columns(2)
    with ch1:
        st.markdown("#### Lunch Cost Breakdown by Country (€/meal)")
        cost_chart_df = df_base.set_index("Name")[["Eat Out (€)", "Home-Prep (€)"]]
        st.bar_chart(cost_chart_df)

    with ch2:
        metric_choice = st.radio(
            "Ranking Metric (5 days/week · 220 workdays)",
            ["Annual Saving (€)", "% of Net Salary"],
            horizontal=True,
        )
        rank_df = df_base.sort_values(metric_choice, ascending=False).set_index("Name")[[metric_choice]]
        st.bar_chart(rank_df)

    st.divider()
    st.markdown("### 🌍 European Country Comparison Matrix (5 Days/Week · 220 Workdays/Year)")
    display_cols = [
        "Country",
        "Eat Out (€)",
        "Home-Prep (€)",
        "Daily Saving (€)",
        "Spent Out / yr (€)",
        "Spent Home / yr (€)",
        "Monthly Saving (€)",
        "Annual Saving (€)",
        "Avg Net Salary / mo (€)",
        "% of Net Salary",
    ]
    st.dataframe(df_base[display_cols], use_container_width=True, hide_index=True)

    st.download_button(
        label="⬇️ Download Country Data (CSV)",
        data=df_base[display_cols].to_csv(index=False).encode("utf-8"),
        file_name="eurolunch_country_comparison.csv",
        mime="text/csv",
    )

    with st.expander("📚 Methodology & Cited Sources", expanded=True):
        st.markdown(
            """
- **Methodology:** Annual savings assume **220 working days/year** (44 working weeks × 5 days, accounting for European paid leave and public holidays), with monthly savings averaged across 12 months (`Annual ÷ 12`) and annual net salary calculated as `Monthly Net × 12`.
- **Restaurant & Meal Prices (2025–2026):** [Numbeo Cost of Living Index](https://www.numbeo.com/cost-of-living/) — Inexpensive restaurant meal benchmarks converted from USD to EUR (~0.92).
- **Average Monthly Net Salaries (After Tax):** [Numbeo Average Monthly Net Salary](https://www.numbeo.com/cost-of-living/prices_by_country.jsp?itemId=105), cross-referenced with [Eurostat](https://ec.europa.eu/eurostat) and [OECD Average Wages](https://www.oecd.org/en/data/indicators/average-wages.html).
- **French Lunch Culture (*Menu du Jour*, *Boulangerie Formule*) & Grocery Costs:** [About-France](https://about-france.com/food-and-eating.htm), [Profee](https://www.profee.com/), and [CountryToLive](https://www.countrytolive.com/).
            """
        )

# ==================== TAB 2: PRESS RELEASE & PRESENTATION ====================
with tab_press:
    mode = st.radio("View Mode", ["🎞️ Presentation Deck (5 Slides)", "📄 Full Press Release"], horizontal=True)

    if mode.startswith("🎞️"):
        if "slide_idx" not in st.session_state:
            st.session_state.slide_idx = 0

        slides = [
            {
                "kicker": "SLIDE 1 OF 5 · THE HEADLINE",
                "title": "One Month Stolen by Paris: How France’s Daily Lunch Habit Costs Workers €2,651 a Year",
                "body": (
                    "New 7-country EuroLunch analysis reveals that eating out every workday quietly drains **nearly an entire month of take-home pay** "
                    "from the average French worker—an **8.0% tax-free raise** waiting inside a lunchbox.\n\n"
                    "- 🇫🇷 **France Annual Savings:** **€2,651 / yr** (€220.92/mo · **96% of 1 month's net pay**)\n"
                    "- 🇨🇭 **Raw Euro Leader:** **€4,598 / yr** in Switzerland (€20.90/day saved)\n"
                    "- 🇮🇹 **Salary Impact Leader:** **14.3% of net pay** in Italy (€3,124/yr on €1,825/mo net)"
                ),
            },
            {
                "kicker": "SLIDE 2 OF 5 · THE FRENCH LUNCH EQUATION",
                "title": "Bistro vs. Lunchbox: The €12.05 Daily Gap",
                "body": (
                    "Across 220 working days a year, French lunch costs vary dramatically by habit:\n\n"
                    "- **Paris Business District:** €22.00 / meal → **€4,840 / year**\n"
                    "- **Casual Bistro / *Menu du Jour*:** €15.80 / meal → **€3,476 / year**\n"
                    "- **Boulangerie *Formule*:** €8.50 / meal → **€1,870 / year**\n"
                    "- **Home-Prepared Lunch:** €3.75 / meal → **€825 / year**\n\n"
                    "**The Verdict:** A daily bistro habit costs **4.2× more** than cooking at home—and in central Paris, eating out can cost nearly **two full months** of average net salary."
                ),
            },
            {
                "kicker": "SLIDE 3 OF 5 · WHAT THE 'STOLEN MONTH' BUYS",
                "title": "Reclaiming €2,651/Year in Real Purchasing Power",
                "body": (
                    "What does bringing lunch from home in France actually unlock over a single year?\n\n"
                    "- 🚄 **27 weekend getaways** on high-speed rail (TGV / Eurostar at ~€95 avg)\n"
                    "- 🛒 **8.3 months of groceries** for a single adult (~€320/month)\n"
                    "- ☕ **946 café espressos** (€2.80 each)—nearly three years of daily coffee\n"
                    "- 📈 **~€36,584 in 10 years** if that €2,651 is invested annually at a 7% return"
                ),
            },
            {
                "kicker": "SLIDE 4 OF 5 · THE EUROPEAN DIVIDE",
                "title": "Raw Euros vs. Paycheck Pain Across 7 Countries",
                "body": (
                    "**Top 3 by Raw Annual Savings (€/yr):**\n"
                    "1. 🇨🇭 **Switzerland:** €4,598/yr (€20.90/day)\n"
                    "2. 🇳🇱 **Netherlands:** €3,454/yr (€15.70/day)\n"
                    "3. 🇬🇧 **United Kingdom:** €3,322/yr (€15.10/day)\n\n"
                    "**Top 3 by % of Net Salary Saved:**\n"
                    "1. 🇮🇹 **Italy:** **14.3%** of net pay (€3,124 vs €1,825/mo)\n"
                    "2. 🇪🇸 **Spain:** **10.4%** of net pay (€2,519 vs €2,025/mo)\n"
                    "3. 🇫🇷 **France:** **8.0%** of net pay (€2,651 vs €2,750/mo)\n\n"
                    "Higher net wages in Switzerland (6.2%) and Germany (6.8%) cushion restaurant prices, while Southern Europe and France feel the sharpest squeeze."
                ),
            },
            {
                "kicker": "SLIDE 5 OF 5 · EVERYDAY CHOICES & TAKEAWAY",
                "title": "Keep the Culture, Reclaim the Paycheck",
                "body": (
                    "1. **You Don't Need 100%:** Bringing lunch just **3 days a week** saves a French worker **€1,591/year**—leaving 2 days for social *menu du jour* lunches with colleagues.\n"
                    "2. **An Instant Tax-Free Raise:** In France, Italy, and Spain, shifting midday habits delivers an **8% to 14% boost** to real take-home pay.\n"
                    "3. **Explore Your Own Numbers:** Switch to **Tab 01 (Data Platform & Dashboard)** to model your city, dining style, and weekly frequency."
                ),
            },
        ]

        idx = st.session_state.slide_idx
        current = slides[idx]

        with st.container(border=True):
            st.caption(current["kicker"])
            st.markdown(f"## {current['title']}")
            st.markdown(current["body"])

        nav1, nav2, nav3 = st.columns([1, 2, 1])
        with nav1:
            if st.button("← Previous Slide", use_container_width=True):
                st.session_state.slide_idx = (idx - 1) % len(slides)
                st.rerun()
        with nav2:
            st.markdown(f"<p style='text-align:center; font-weight:600;'>Slide {idx + 1} of {len(slides)}</p>", unsafe_allow_html=True)
        with nav3:
            if st.button("Next Slide →", use_container_width=True):
                st.session_state.slide_idx = (idx + 1) % len(slides)
                st.rerun()
    else:
        st.download_button(
            label="⬇️ Download Press Release (.txt)",
            data=PRESS_RELEASE_TEXT.encode("utf-8"),
            file_name="eurolunch_press_release.txt",
            mime="text/plain",
        )
        st.markdown(PRESS_RELEASE_TEXT.replace("\n", "  \n"))
