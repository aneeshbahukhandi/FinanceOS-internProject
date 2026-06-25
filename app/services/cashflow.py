import pandas as pd


def get_cash_position():

    df = pd.read_csv(
        "app/data/generated/transactions.csv"
    )

    total_cash = df["amount"].sum()

    return {
        "cash_balance": float(total_cash)
    }