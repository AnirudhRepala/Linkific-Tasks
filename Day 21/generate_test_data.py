from faker import Faker
import csv

fake = Faker()

# Generate 10 synthetic customer records
customers = []

for customer_id in range(1, 11):
    customer = {
        "customer_id": customer_id,
        "name": fake.name(),
        "email": fake.email(),
        "city": fake.city(),
        "phone": fake.phone_number()
    }
    customers.append(customer)

# Save data into a CSV file
with open("synthetic_customers.csv", "w", newline="") as file:
    fieldnames = ["customer_id", "name", "email", "city", "phone"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(customers)

print("10 synthetic customer records generated successfully!")