import random
from datetime import datetime, timedelta


def generate_invoices(customers, config):

    invoices = []

    invoice_id = 1

    start_date = datetime(2025, 1, 1)

    for day in range(config["num_days"]):

        current_day = start_date + timedelta(days=day)

        for _ in range(config["daily_invoice_volume"]):

            customer = random.choice(customers)

            amount = random.randint(
                10000,
                100000
            )

            due_date = current_day + timedelta(days=30)

            invoice = {
                "invoice_id": f"INV_{invoice_id}",
                "customer_id": customer["entity_id"],
                "amount": amount,
                "invoice_date": current_day.date(),
                "due_date": due_date.date()
            }

            invoices.append(invoice)

            invoice_id += 1

    return invoices