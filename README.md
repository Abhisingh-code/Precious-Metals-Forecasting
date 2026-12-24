# Precious Metals Price Forecasting

### Dashboard Link

[Watch the walkthrough](walkthrough.mp4)

## Problem Statement

Could a forecasting model beat the simple strategy of using the last observed closing price for gold, silver and platinum?

I compared Prophet, Random Forest and LSTM against a last-close baseline for gold, silver and platinum.

**Python | Pandas | Prophet | Scikit-learn | TensorFlow | Streamlit | Power BI**

### Steps followed

- **Step 1.** Aligned closing prices across trading dates and split the data chronologically.

- **Step 2.** Calculated returns, lagged prices and moving averages over 7, 30 and 90 sessions.

- **Step 3.** Used 60-session sequences for the LSTM and fitted its scaler on training data only.

- **Step 4.** Compared MAE, RMSE and MAPE against the last closing price.

- **Step 5.** Evaluated each model on the same **63 trading dates per metal**, from **14 September to 10 December 2026**. The forward projections are separate from this test.

**Calculation**

```text
MAPE (%) = mean(|Actual − Forecast| / |Actual|) × 100
```

## Report Snapshot

### 1. Market Overview

![Gold, silver and platinum prices in INR, daily returns, year-to-date changes and historical trends from 2000 to 2026](Dashboard-Screenshots/01-overview.webp)

### 2. 2027 Forecast

![Prophet forecasts for gold, silver and platinum in March 2027 with 80% prediction intervals](Dashboard-Screenshots/02-2027-forecast.webp)

### 3. Model Performance Comparison

![Gold price predictions and errors for Prophet, Random Forest, LSTM and the last-close baseline from 14 September to 10 December 2026](Dashboard-Screenshots/03-model-comparison.webp)

## Insights

### [1] Forecast accuracy

Prophet had the lowest mean absolute percentage error for each metal. Lower values indicate smaller relative errors. The CSV stores these rates as fractions.

| Metal | Prophet | Random Forest | LSTM | Last close |
|---|---:|---:|---:|---:|
| Gold | 6.25% | 10.75% | 56.33% | 9.92% |
| Silver | 14.88% | 25.31% | 68.57% | 22.83% |
| Platinum | 10.85% | 17.34% | 19.44% | 17.35% |

### [2] Improvement over the last close

Prophet reduced error by **3.67 percentage points for gold**, **7.95 for silver** and **6.50 for platinum**. Silver still had the largest percentage error.

### [3] Limits of the test

Random Forest narrowly beat the baseline for platinum. LSTM had higher errors than the baseline for all three metals. A single test period cannot establish future performance.

## Project Files

- [`walkthrough.mp4`](walkthrough.mp4) — Power BI dashboard walkthrough
- [`evaluation.ipynb`](evaluation.ipynb) — Model training and evaluation
- [`app.py`](app.py) — Interactive Prophet demo
- [`Datasets/`](Datasets/) — Features, projections, predictions and evaluation scores
- [`Dashboard-Screenshots/`](Dashboard-Screenshots/) — Three Power BI dashboard screenshots
- [`requirements.txt`](requirements.txt) — Python dependencies

<details>
<summary>Run the notebook and Streamlit app</summary>

In a Python 3.11 virtual environment, run `python -m pip install -r requirements.txt` and `jupyter notebook evaluation.ipynb`. Run the notebook from this directory. It reads the three feature files in `Datasets/`, splits by date, constructs lag and rolling features, fits the sequence scaler on training data and exports MAE, RMSE and MAPE. Save a copy of the supplied scores before retraining as results may vary.

Run `python -m streamlit run app.py` for the separate Prophet demonstration. It uses a fixed ₹83 per USD for illustration. The forward forecast files are projections, separate from the holdout scores. This is an educational comparison.

</details>

### Author

**Abhishek Singh Janawa**

🔗 [**GitHub Repository**](https://github.com/Abhisingh-code/Precious-Metals-Forecasting) · [LinkedIn](https://www.linkedin.com/in/abhishek-singh-janawa-6b717415a/)
