import json
import os

def create_forecasting_notebook():
    os.makedirs('notebooks', exist_ok=True)
    cells = [
        {
            'cell_type': 'markdown',
            'metadata': {},
            'source': [
                '# Phase 6 — E-Commerce Monthly Sales Forecasting\n',
                '**Dataset**: Kaggle Global Superstore Sales (2011 - 2014)\n',
                '**Model Architecture**: Holt-Winters Exponential Smoothing (Additive Trend, Additive Seasonality)\n',
                '\n',
                '## Objectives:\n',
                '- Aggregate historical sales data into 48 monthly periods.\n',
                '- Evaluate out-of-sample forecast accuracy on test year 2014.\n',
                '- Project 12-month future sales for 2015 with confidence bounds.'
            ]
        },
        {
            'cell_type': 'code',
            'execution_count': None,
            'metadata': {},
            'outputs': [],
            'source': [
                'import pandas as pd\n',
                'import numpy as np\n',
                'import matplotlib.pyplot as plt\n',
                'from statsmodels.tsa.holtwinters import ExponentialSmoothing\n',
                'from sklearn.metrics import mean_absolute_error, root_mean_squared_error\n',
                '\n',
                '# Load Cleaned Data\n',
                'df = pd.read_csv("../data/cleaned/superstore_cleaned.csv")\n',
                'df["order_date"] = pd.to_datetime(df["order_date"])\n',
                'monthly = df.set_index("order_date").resample("MS")["sales"].sum().reset_index()\n',
                'monthly.head()'
            ]
        },
        {
            'cell_type': 'markdown',
            'metadata': {},
            'source': ['### 1. Train / Test Out-of-Sample Evaluation']
        },
        {
            'cell_type': 'code',
            'execution_count': None,
            'metadata': {},
            'outputs': [],
            'source': [
                'train = monthly.iloc[:-12]\n',
                'test = monthly.iloc[-12:]\n',
                '\n',
                'model = ExponentialSmoothing(train["sales"], trend="add", seasonal="add", seasonal_periods=12).fit()\n',
                'test_preds = model.forecast(12)\n',
                '\n',
                'mae = mean_absolute_error(test["sales"], test_preds)\n',
                'rmse = root_mean_squared_error(test["sales"], test_preds)\n',
                'mape = np.mean(np.abs((test["sales"].values - test_preds.values) / test["sales"].values)) * 100\n',
                '\n',
                'print(f"MAE:  ${mae:,.2f}")\n',
                'print(f"RMSE: ${rmse:,.2f}")\n',
                'print(f"MAPE: {mape:.2f}%")'
            ]
        }
    ]

    nb = {
        'cells': cells,
        'metadata': {'language_info': {'name': 'python'}},
        'nbformat': 4,
        'nbformat_minor': 2
    }

    with open('notebooks/02_sales_forecasting.ipynb', 'w') as f:
        json.dump(nb, f, indent=2)
    print("Successfully built notebooks/02_sales_forecasting.ipynb")

if __name__ == "__main__":
    create_forecasting_notebook()
