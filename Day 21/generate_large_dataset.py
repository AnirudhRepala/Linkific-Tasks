import csv
from faker import Faker

fake = Faker()

with open("large_synthetic_customers.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["customer_id", "name", "email", "city", "phone"])

    for customer_id in range(1, 10001):
        writer.writerow([
            customer_id,
            fake.name(),
            fake.email(),
            fake.city(),
            fake.phone_number()
        ])

print("10,000 synthetic customer records generated successfully!")