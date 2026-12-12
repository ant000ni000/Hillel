import csv
import os
import random
products = [("Laptop", "Electronics", 1000.00),
    ("Smartphone", "Electronics", 800.00),
    ("Monitor", "Electronics", 300.00),
    ("Headphones", "Electronics", 150.00),
    ("USB Cable", "Accessories", 10.00),
    ("Keyboard", "Accessories", 50.00),
    ("Mouse", "Accessories", 30.00),
    ("Office Chair", "Furniture", 250.00),
    ("Desk", "Furniture", 400.00),
    ("Bookshelf", "Furniture", 180.00),]

statuses = ["completed", "completed", "completed", "cancelled", "pending"]#хочу щоб завершених було більше за всіх, тому 3 рази completed
os.makedirs("data", exist_ok=True)
with open("data/sales.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["id", "product", "category","quantity", "price", "status"])

    for sale_id in range(1, 121):
        product, category, price = random.choice(products)
        writer.writerow([sale_id,product,category, random.randint(1, 5),f"{price:.2f}", random.choice(statuses) ])

print("Successfully generated 120 sales records.")
