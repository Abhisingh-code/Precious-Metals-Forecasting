# 📈 Precious Metals Price Forecasting | Python & Power BI

I tested whether **Prophet, Random Forest and LSTM** could forecast gold, silver and platinum prices more accurately than carrying forward the last known closing price.

### 📊 Project Overview

- **3 metals** | **3 forecasting models** | **1 baseline**
- **63 shared trading dates** per metal from **14 September to 10 December 2026**
- **Prophet** had the lowest percentage error for all three metals in this test.

### 🛠️ Tools & Skills

**Python | Pandas | Prophet | Scikit-learn | TensorFlow | Streamlit | Power BI**

### 🔧 Key Work Performed

- **Data preparation** — Aligned closing prices across trading dates and split the data chronologically.
- **Feature engineering** — Calculated returns, lagged prices and moving averages over 7, 30 and 90 sessions.
- **Model training** — Used 60-session sequences for the LSTM and fitted its scaler on training data only.
- **Evaluation** — Compared MAE, RMSE and MAPE against the last closing price.

### 📌 Dashboard Pages

- **Market Overview** — Historical prices and returns
- **2027 Forecast** — Projected prices and uncertainty intervals
- **Model Performance** — Errors and actual versus predicted prices

### 📂 Project Files

- [`walkthrough.mp4`](walkthrough.mp4) — Power BI dashboard walkthrough
- [`evaluation.ipynb`](evaluation.ipynb) — Model training and evaluation
- [`app.py`](app.py) — Interactive Prophet demo
- [`Datasets/`](Datasets/) — Features, projections, predictions and evaluation scores
- [`Dashboard-Screenshots/`](Dashboard-Screenshots/) — Dashboard preview
- [`requirements.txt`](requirements.txt) — Python dependencies

### 💡 Mean Absolute Percentage Error

Lower values indicate smaller relative errors. The CSV stores MAPE as a fraction.

| Metal | Prophet | Random Forest | LSTM | Last close |
|---|---:|---:|---:|---:|
| Gold | 6.25% | 10.75% | 56.33% | 9.92% |
| Silver | 14.88% | 25.31% | 68.57% | 22.83% |
| Platinum | 10.85% | 17.34% | 19.44% | 17.35% |

Prophet beat the baseline for all three metals in this window. Random Forest and LSTM did not consistently beat it. One holdout cannot establish how the ranking will change across market cycles.

<details>
<summary>View dashboard preview</summary>

![Gold closing prices and forecast comparison](Dashboard-Screenshots/gold.png)

</details>

<details>
<summary>Run the notebook and Streamlit app</summary>

In a Python 3.11 virtual environment, run `python -m pip install -r requirements.txt` and `jupyter notebook evaluation.ipynb`. Run the notebook from this directory. It reads the three feature files in `Datasets/`, splits by date, constructs lag and rolling features, fits the sequence scaler on training data and exports MAE, RMSE and MAPE. Save a copy of the supplied scores before retraining as results may vary.

Run `python -m streamlit run app.py` for the separate Prophet demonstration. It uses a fixed ₹83 per USD for illustration. The forward forecast files are projections, separate from the holdout scores. This is an educational comparison.

</details>

### 👤 Author

**Abhishek Singh Janawa**

🔗 [**GitHub Repository**](https://github.com/Abhisingh-code/Precious-Metals-Forecasting) · [LinkedIn](https://www.linkedin.com/in/abhishek-singh-janawa-6b717415a/)
