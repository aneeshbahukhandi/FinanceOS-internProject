import random


def generate_payment_behavior(invoices):

    payment_behavior = []

    for invoice in invoices:

        probability = random.random()

        # 35% late
        if probability < 0.35:
            delay_days = random.randint(1, 20)

        # 10% early
        elif probability < 0.45:
            delay_days = random.randint(-5, -1)

        # 55% on time
        else:
            delay_days = 0

        payment_behavior.append(
            {
                "invoice_id": invoice["invoice_id"],
                "delay_days": delay_days
            }
        )

    return payment_behavior