from config import CONFIG
from entities import generate_entities
from invoices import generate_invoices
from behavior import generate_payment_behavior
from app.data.seed.transaction import generate_transactions
import pandas as pd
import os

# Generate data
customers, vendors = generate_entities(CONFIG)
invoices = generate_invoices(
    customers,
    CONFIG
)
payment_behavior = generate_payment_behavior(invoices)
transactions = generate_transactions(
    invoices,
    payment_behavior
)

# Create output folder if it doesn't exist
os.makedirs("../generated", exist_ok=True)

# Convert to DataFrames
customers_df = pd.DataFrame(customers)
vendors_df = pd.DataFrame(vendors)
invoices_df = pd.DataFrame(invoices)
payment_behavior_df = pd.DataFrame(payment_behavior)
transactions_df = pd.DataFrame(transactions)

# Save CSV files
customers_df.to_csv(
    "../generated/customers.csv",
    index=False
)

vendors_df.to_csv(
    "../generated/vendors.csv",
    index=False
)
invoices_df.to_csv(
    "../generated/invoices.csv",
    index=False
)
payment_behavior_df.to_csv(
    "../generated/payment_behavior.csv",
    index=False
)
transactions_df.to_csv(
    "../generated/transactions.csv",
    index=False
)
print("CSV files created successfully!")