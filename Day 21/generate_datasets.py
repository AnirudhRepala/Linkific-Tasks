import csv
from faker import Faker
import random

fake = Faker()

# Generate 10 users
users = []
for user_id in range(1, 11):
    users.append({
        "user_id": user_id,
        "name": fake.name(),
        "email": fake.email()
    })

# Generate 10 products
products = []
for product_id in range(1, 11):
    products.append({
        "product_id": product_id,
        "product_name": fake.word().capitalize(),
        "price": round(random.uniform(100, 5000), 2)
    })

# Generate 20 orders linked to users and products
orders = []
for order_id in range(1, 21):
    orders.append({
        "order_id": order_id,
        "user_id": random.randint(1, 10),
        "product_id": random.randint(1, 10),
        "quantity": random.randint(1, 5)
    })

# Save each dataset as a CSV file
datasets = {
    "synthetic_users.csv": users,
    "synthetic_products.csv": products,
    "synthetic_orders.csv": orders
}

for filename, data in datasets.items():
    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)

print("Users, products and orders datasets generated successfully!")