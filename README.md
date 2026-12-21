# Precious metals price forecasting

Can a forecasting model beat simply carrying forward the last known closing price? I compared three models against that baseline on 63 shared trading dates from 14 September to 10 December 2026.

![Gold closing price and model comparison](gold.png)

[Power BI walkthrough](walkthrough.mp4) · [Model scores](Model_Evaluation.csv) · [Held-out predictions](Holdout_Predictions.csv)

## Mean absolute percentage error

Lower values indicate smaller relative errors. The CSV stores MAPE as a fraction.

| Metal | Prophet | Random Forest | LSTM | Last close |
|---|---:|---:|---:|---:|
| Gold | 6.25% | 10.75% | 56.33% | 9.92% |
| Silver | 14.88% | 25.31% | 68.57% | 22.83% |
| Platinum | 10.85% | 17.34% | 19.44% | 17.35% |

Prophet beat the baseline for all three metals in this window. Random Forest and LSTM did not consistently beat it. One holdout cannot establish how the ranking will change across market cycles.

## Reproduce the work

In a Python 3.11 virtual environment, run `python -m pip install -r requirements.txt` and `jupyter notebook evaluation.ipynb`. Run the notebook from this directory. It reads the three feature files, splits by date, constructs lag and rolling features, fits the sequence scaler on training data and exports MAE, RMSE and MAPE. Save a copy of the supplied scores before retraining as results may vary.

Run `python -m streamlit run app.py` for the separate Prophet demonstration. It uses a fixed ₹83 per USD for illustration. The forward forecast files are projections, separate from the holdout scores. This is an educational comparison.
