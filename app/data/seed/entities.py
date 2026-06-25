import random

def generate_entities(config):

    customers = []
    vendors = []

    # Generate Customers
    for i in range(config["num_customers"]):

        customer = {
            "entity_id": f"CUST_{i+1}",
            "type": "customer",
            "industry": random.choice(
                ["Retail", "Manufacturing", "Technology"]
            ),
            "risk_score": round(
                random.uniform(0.1, 0.9), 2
            )
        }

        customers.append(customer)

    # Generate Vendors
    for i in range(config["num_vendors"]):

        vendor = {
            "entity_id": f"VEND_{i+1}",
            "type": "vendor",
            "risk_score": round(
                random.uniform(0.1, 0.7), 2
            )
        }

        vendors.append(vendor)

    return customers, vendors