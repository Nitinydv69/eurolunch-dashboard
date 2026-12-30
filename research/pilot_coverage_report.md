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
