import pandas as pd

def get_cashflow_forecast():
    df = pd.read_csv("app/data/generated/transactions.csv")

    daily_avg = df["amount"].mean()

    predicted_inflow = round(daily_avg * 30, 2)

    return {
        "predicted_inflow_30_days": predicted_inflow,
        "forecast_method": "moving_average"
    }