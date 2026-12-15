# Smart Sales Forecasting & Business Intelligence System

Forecasts weekly store sales for Walmart's 45 stores 12 weeks ahead, compares models against a
seasonal baseline, and presents results in an interactive dashboard and a Streamlit app.

**Live app:** [add your Streamlit link here]

## Business problem
Retailers must plan staff and budgets ahead. Under-predicting demand risks stock-outs;
over-predicting risks overstock. This project forecasts store-level weekly sales.

## Dataset
[Walmart Dataset (Kaggle, Yasser H)](https://www.kaggle.com/datasets/yasserh/walmart-dataset):
6,435 rows, 45 stores, weekly sales. Columns: Store, Date, Weekly_Sales, Holiday_Flag,
Temperature, Fuel_Price, CPI, Unemployment.

**Not in the data:** product, price, promotion and inventory information.

## Approach
1. Cleaned and validated dates (day-first), gaps and duplicates.
2. EDA: store ranking, seasonality, holiday effect.
3. Features: sales 12 and 52 weeks earlier, 4-week rolling average, week, month, holiday flag, store.
   Weather and economic columns are not used because they are unknown for future weeks.
4. Chronological split: 52 weeks train, 13 validation, 26 test (no random split).
5. Models: Seasonal Naive baseline, Ridge Regression, Random Forest.
6. Metrics: MAE, RMSE, WAPE (total error as a percentage of total sales).

## Results
Validation (13 weeks):

| Model | MAE | RMSE | WAPE % |
|---|---|---|---|
| Random Forest | 60,484 | 94,294 | 5.78 |
| Seasonal Naive | 65,955 | 96,482 | 6.30 |
| Ridge Regression | 77,284 | 108,911 | 7.38 |

Test on 26 unseen weeks (May-Oct 2012):

| Model | MAE | RMSE | WAPE % |
|---|---|---|---|
| **Random Forest** | **46,803** | **71,941** | **4.49** |
| Seasonal Naive | 54,031 | 81,786 | 5.19 |

- Random Forest reduces error by about 13% versus the baseline.
- Overall bias on test is -0.90% (slightly under-predicts).
- Chain-level weekly error on test is 1.85%; store-level error is larger.

## Key insights
- The week before Christmas (2012-12-21) is the highest forecast week; Thanksgiving week also jumps sharply.
- Flagged holiday weeks average 7.8% higher sales than normal weeks.
- The largest test miss was the week of 2012-07-06 (-6.7%).

## Limitations
- Store-level weekly forecasts only. No product, price, promotion or inventory data, so it
  does not optimise stock levels.
- Under-predicts one-off spikes (for example the 4 July week, which the dataset does not flag).
- Only 26 test weeks and under 3 years of history.
- The forecast range is based on past test error, not a statistical confidence interval.
- Future holiday flags (Thanksgiving, Christmas) are assumed from the dataset's own pattern.

## Run it
```bash
pip install -r requirements.txt
streamlit run app.py
```
Notebook: `notebook/` (Google Colab). Power BI: import the CSVs in `powerbi/`.

## Tools
Python, pandas, scikit-learn, Plotly, Streamlit, Power BI.
