# Six-Capital Pilot — Initial Collection Coverage

**Snapshot date:** 2026-12-30  
**Pilot cities:** Paris, Rome, Berlin, Madrid, Amsterdam, Warsaw  
**Status:** Preliminary menu-source capture only. This is not a completed representative sample and must not be used to publish country or city rankings.

## 1. Collection status

| Capital | Restaurant observations captured | Target | Grocery retailers captured | Status |
|---|---:|---:|---:|---|
| Paris | 3 | 5 minimum | 0 | Restaurant pilot partial |
| Rome | 2 | 5 minimum | 0 | Restaurant pilot partial |
| Berlin | 3 | 5 minimum | 0 | Restaurant pilot partial |
| Madrid | 2 | 5 minimum | 0 | Restaurant pilot partial |
| Amsterdam | 2 | 5 minimum | 0 | Restaurant pilot partial |
| Warsaw | 3 | 5 minimum | 0 | Restaurant pilot partial |
| **Total** | **15** | **30 minimum** | **0 of 12 target** | **Incomplete** |

Restaurant observations are stored in `data/raw/restaurant_observations.csv`. The current sample is a discovery set of official published menus. The sample is not random and is not representative of the typical restaurant in each capital.

## 2. Why no city medians are published yet

The pages show materially different lunch products:
- Multi-course fixed menus (sometimes with drinks, dessert, or coffee).
- Single main dishes or a la carte lunch items.
- Premium lunch experiences.

For example, the Madrid menu listings include first and second courses with bread, a drink and dessert/coffee, while Amsterdam's Hendrik page lists individual dishes and sandwiches. Treating these as one identical "restaurant lunch price" would create a misleading comparison.

All 15 rows are therefore marked `include_primary=false` pending harmonisation. They remain useful as source leads and as a starting point for the manual review. A follow-up collection pass should focus on a consistent product definition, ideally one main course without a drink, dessert or service add-on, or else compare set-menu bundles in a separate stratum.

## 3. Initial observations (not city estimates)

- Paris: three published weekday lunch offers were captured, from €19.90 to €23.50 depending on bundle format.
- Rome: two fixed lunch offers were captured, €18 and €30; the latter is a premium-format lunch and should be analysed separately.
- Berlin: three lunch offers were captured, from €9.90 to €15.90; menu inclusion differs.
- Madrid: two multi-course lunch menus were captured, €11 and €15, with different included items.
- Amsterdam: two a la carte lunch items were captured, €12.50 and €13.50; these are single-item prices, not set menus.
- Warsaw: three weekday lunch offers were captured, PLN 34.90–45.00. ECB reference conversion is stored separately in `data/raw/ecb_fx_rates.csv`.

These ranges describe only the pages found, not the distribution of restaurant prices in each city.

## 4. Currency conversion

The pilot uses the ECB reference rate dated 2026-12-29 for PLN: 1 EUR = 4.4350 PLN. Since the pilot snapshot is 2026-12-30 and the ECB rate is normally published on working days, the 29 December rate is the nearest preceding available reference rate. The ECB says its reference rates are for information and strongly discourages transaction use.

## 5. Grocery data status

No grocery ingredient prices have been accepted into the pilot dataset yet. The raw grocery file contains only its schema header. This is deliberate: retailer product pages often show location-dependent availability, membership promotions, or temporary discounts. We should not use an expired promotion or a national price as though it were a verified capital-city shelf price.

Next collection step:
1. Select two mainstream retailers for each of the six capitals.
2. Confirm local delivery/postcode coverage and standard shelf prices.
3. Capture package size and price for rice, chickpeas, carrot, tomato, courgette, olive oil, lemon, salt and pepper.
4. Calculate recipe ingredient cost using EUROLUNCH-R01 v1.0.
5. Keep promotions in a separate field and exclude them from the primary basket estimate.

## 6. Wage data status

The Eurostat extraction file currently contains the schema only. Eurostat's earn_nt_net dataset was updated 10 November 2026 and covers 2000–2025. The correct extract must explicitly select:
- Annual frequency
- Currency = Euro
- Earnings structure = Net earnings
- Earnings case = Single person without children earning 100% of average earnings
- Reference year = latest common complete year for the six pilot countries

Do not copy the default 50%-of-average earnings view or a PPS series. Preserve Eurostat flags and dimensions in the raw extract.

## 7. Source pages captured

### Paris
- [Biondi — lunch formula](https://www.biondi-restaurant.fr/menu/)
- [La Baraque — weekday déjeuner](https://labaraque.com/dejeuner/)
- [Chez Paul — lunch set menu](https://chezpaul.com/en/offer-a-good-restaurant/)

### Rome
- [La Tavernetta 48 — menu pranzo](https://www.latavernetta48.com/menu-pranzo)
- [Zuma Rome — weekday Ebisu lunch](https://www.zumarestaurant.com/it/rome/whats-on/weekday-lunch-at-zuma)

### Berlin
- [Bellucci — weekday lunch](https://bellucci.de/en/lunch/)
- [La Esperanza — lunch menu](https://laesperanza.de/en/lunch-menu/)
- [Luardi — lunch offer](https://luardi.de/en)

### Madrid
- [Olimpia & Teresa — menú diario](https://olimpiayteresa.com/menu-diario/)
- [Madrid Madriz — menú del día](https://www.restaurantesmadridmadriz.es/menu-del-dia/)

### Amsterdam
- [Hendrik Amsterdam — lunch menu](https://restauranthendrik.nl/en/amsterdam/menu/lunch/)
- [Il Primo — lunch in Amsterdam](https://ilprimoristorante.nl/lunch-amsterdam/)

### Warsaw
- [Dřevný Kocůr — weekday lunch](https://drevnykocur.pl/warszawaform/en/lunch/)
- [Wi-Taj — weekday lunch](https://wi-taj.pl/en/lunch/)
- [The Exchange — lunch menu](https://the-exchange.pl/lunch-menu/)

## 8. Go/no-go decision

**No-go for savings calculations or city rankings at this stage.** We have 15 official menu leads, but all six cities are below the minimum five observations and the meal formats are not yet harmonised. Grocery and wage inputs are not yet collected. Continue collection and validation before calculating savings.

## 9. Retailer price leads (not accepted as city observations)

A separate lead file now records ten online product-price references in Italy, France, Poland and the Netherlands: `research/retailer_price_leads.csv`. These are leads for local verification, not eligible grocery observations. Some listings are out of stock, some depend on the selected store or delivery postcode, and some products do not match the recipe form (for example, dry chickpeas versus cooked/drained chickpeas). The lead file records these limitations explicitly. No recipe cost has been calculated from these leads.

Examples:
- Conad online lists 1 kg rice at €2.49, but the product page showed unavailable/out of stock at capture time.
- Carrefour lists a 530 g net-drained chickpea can at €1.19, while warning that price depends on the selected store or delivery mode.
- Auchan Poland lists rice, carrots, tomatoes and courgettes, but the delivery/store postcode has not been validated for Warsaw.
- Albert Heijn's online recipe/product listing shows rice and olive oil prices, but a specific Amsterdam store and current stock have not been confirmed.

These leads must be replaced or confirmed against the selected local retailer store before they enter `data/raw/grocery_observations.csv`. See the direct URLs and notes in the lead file.


## 10. Grocery price discovery pass — 2026-12-30

A further web research pass added 14 retailer price leads (G011–G024) to `research/retailer_price_leads.csv`. These remain **leads, not accepted city observations**.

| Capital | New leads | What was found | Main limitation |
|---|---:|---|---|
| Paris | 4 | Carrefour rice, drained chickpeas, courgette and tomatoes | Carrefour price depends on selected store / delivery mode; no Paris store was selected |
| Rome | 2 | Conad rice and chickpeas | Both pages explicitly showed out of stock; delivery store not verified |
| Berlin | 1 | REWE long-grain rice via Wolt | One product only; third-party marketplace listing, Pankow branch |
| Madrid | 0 | No suitable official product-price page validated in this pass | No basket prices added |
| Amsterdam | 7 | AH rice, chickpeas, tomatoes, courgette, carrots, olive oil and lemon | Store selection not confirmed; chickpea drained weight, courgette mass and lemon juice yield unresolved |
| Warsaw | 0 | Existing Auchan leads retained | Existing store evidence points to Marki, outside Warsaw city; not accepted as a Warsaw-city price |

### Useful captured price points (not city estimates)

- Paris Carrefour: long-grain rice 1 kg €1.75; chickpeas 530 g net drained €1.19; courgette €2.69/kg; tomatoes €4.68/kg. Carrefour explicitly says product prices depend on the selected store or collection/delivery method. Sources: [rice category](https://www.carrefour.fr/r/epicerie-salee/pates-riz-feculents), [chickpeas product](https://www.carrefour.fr/p/pois-chiches-carrefour-classic-3560070329410), [fruit and vegetable category](https://www.carrefour.fr/r/fruits-et-legumes?page=1).
- Rome Conad: rice 1 kg €2.29 and chickpeas 400 g €1.79, but both product pages showed out-of-stock status. They are recorded as leads only and excluded from costing. Sources: [rice](https://spesaonline.conad.it/p/conad-roma-1-kg--203736), [chickpeas](https://spesaonline.conad.it/p/conad-ceci-400-g--401871).
- Berlin REWE via Wolt: Oryza long-grain rice 1 kg €3.59 at the Pankow delivery branch. This is a third-party marketplace price, not a full REWE basket. Source: [REWE Pankow rice listing](https://wolt.com/de/deu/berlin/venue/rewe-sofort-lieferung-pankow/items/reis-45).
- Amsterdam AH: white rice 1 kg €1.99; chickpeas 400 g €0.89; tomatoes 500 g €1.99; courgette €0.85 each; snack carrots 150 g €0.99; olive oil 1 L €7.99; lemon €0.75 each. Store selection is not confirmed, and some package/edible-yield details are unresolved. Sources: [rice](https://www.ah.nl/producten/product/wi421641/witte-rijst), [chickpeas](https://www.ah.nl/producten/product/wi167873/kikkererwten), [tomatoes](https://www.ah.nl/producten/product/wi4088/tomaten), [courgette](https://www.ah.nl/producten/product/wi4164/ah-courgette), [vegetable category](https://www.ah.nl/producten/6401/groente-aardappelen), [AH recipe/product listing](https://www.ah.nl/allerhande/recepten/peulvruchten).

### Decision

No grocery basket total is calculated. Even where unit prices allow a provisional ingredient allocation, the complete recipe cannot be costed consistently until local store selection, chickpea drained weight, produce mass and lemon yield are confirmed. The new leads do not increase the count of accepted grocery observations or verified retailers in the source register.

Next: validate a specific store/postcode per capital, capture the complete ingredient basket at that store, then obtain the Eurostat wage extract with explicit dimensions. Do not rank cities until these checks pass.


## 11. Wage benchmark cross-check — 2025

A provisional secondary transcription has been added at `data/raw/net_earnings_secondary_crosscheck.csv` for the six pilot countries. It reports annual nominal-euro net earnings for a single person without children at 100% of average earnings:

| Country | 2025 annual net earnings |
|---|---:|
| France | €32,346 |
| Germany | €36,535 |
| Italy | €27,788 |
| Spain | €27,041 |
| Netherlands | €40,793 |
| Poland | €19,086 |

The figures are reported by Civitascope as derived from Eurostat's `earn_nt_net` dataset. Eurostat confirms that this dataset covers 2000–2025 and reports annual net earnings in euro, national currency and PPS. However, the six values above are **not yet a direct Eurostat API extract**. They are stored separately as a secondary cross-check and must not be silently promoted into the official raw extract. The official raw file `data/raw/eurostat_net_earnings.csv` remains header-only pending direct extraction and flag/dimension verification.

Sources: [Eurostat dataset](https://ec.europa.eu/eurostat/databrowser/view/earn_nt_net/default/table?lang=en) and [Civitascope's 2025 table and country values](https://civitascope.eu/en/net-annual-earnings-of-an-average-single-worker-in-the-eu-2025).

**Important interpretation:** these are national illustrative net-earnings benchmarks, not city-specific salaries or the income of a typical individual in the capital. They can provide context only after the restaurant and home-lunch measures are validated. Do not use the PPS version in nominal-euro calculations.
