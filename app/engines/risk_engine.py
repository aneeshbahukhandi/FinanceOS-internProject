import pandas as pd


def calculate_risk_scores():

    invoices = pd.read_csv(
        "app/data/generated/invoices.csv"
    )

    behavior = pd.read_csv(
        "app/data/generated/payment_behavior.csv"
    )

    # Merge invoice and payment data
    data = invoices.merge(
        behavior,
        on="invoice_id"
    )

    # Average delay per customer
    delay_stats = (
        data.groupby("customer_id")["delay_days"]
        .mean()
        .reset_index()
    )

    # Average invoice amount per customer
    amount_stats = (
        data.groupby("customer_id")["amount"]
        .mean()
        .reset_index()
    )

    # Combine metrics
    customer_risk = delay_stats.merge(
        amount_stats,
        on="customer_id"
    )

    # Risk Score Formula
    customer_risk["risk_score"] = (
        customer_risk["delay_days"] * 4
        + customer_risk["amount"] / 10000
    )

    # Limit score between 0 and 100
    customer_risk["risk_score"] = (
        customer_risk["risk_score"]
        .clip(0, 100)
        .round(2)
    )

    # Sort highest risk first
    customer_risk = customer_risk.sort_values(
        "risk_score",
        ascending=False
    )

    return customer_risk


if __name__ == "__main__":
    print(calculate_risk_scores().head())