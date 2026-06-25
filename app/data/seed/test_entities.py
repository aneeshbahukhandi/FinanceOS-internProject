from config import CONFIG
from entities import generate_entities

customers, vendors = generate_entities(CONFIG)

print("Customers:")
print(customers[:5])

print("\nVendors:")
print(vendors[:5])