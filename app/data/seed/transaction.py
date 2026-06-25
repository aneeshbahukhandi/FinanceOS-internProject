from datetime import timedelta


def generate_transactions(invoices, payment_behavior):

    transactions = []

    for i in range(len(invoices)):

        invoice = invoices[i]
        behavior = payment_behavior[i]

        payment_date = (
            invoice["due_date"]
            + timedelta(days=behavior["delay_days"])
        )

        transaction = {
            "txn_id": f"TXN_{i+1}",
            "invoice_id": invoice["invoice_id"],
            "amount": invoice["amount"],
            "payment_date": payment_date
        }

        transactions.append(transaction)

    return transactions