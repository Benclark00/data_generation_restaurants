import pandas as pd
import random
import os
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

# 1. Generate Stores (3 stores)
stores = []
for i in range(1, 4):
    stores.append({
        "store_id": i,
        "name": f"Restaurant {fake.street_name()}",
        "city": fake.city(),
        "square_footage": random.randint(1500, 3000),
        "operating_cost_monthly": random.randint(8000, 15000)
    })
pd.DataFrame(stores).to_csv(os.path.join('data_folder', "stores.csv"), index=False)

# 2. Generate Products (15 items)
products = []
for i in range(1, 16):
    cost = random.randint(2, 10)
    products.append({
        "product_id": i,
        "name": fake.word().capitalize() + " " + random.choice(["Pizza", "Salad", "Wings", "Sandwich"]),
        "unit_cost": cost,
        "menu_price": cost * random.uniform(2.5, 4.0)
    })
pd.DataFrame(products).to_csv(os.path.join('data_folder', "products.csv"), index=False)

# 3. Generate Sales Data (Last 90 days)
sales = []
for date in [datetime.now() - timedelta(days=x) for x in range(90)]:
    for store in stores:
        for product in products:
            # Randomly decide if this product sold today (60% chance)
            if random.random() > 0.4:
                sales.append({
                    "date": date.strftime("%Y-%m-%d"),
                    "store_id": store["store_id"],
                    "product_id": product["product_id"],
                    "quantity_sold": random.randint(1, 20),
                    "discount_rate": random.choice([0, 0, 0, 0.1, 0.2]) # Occasional discounts
                })
pd.DataFrame(sales).to_csv(os.path.join('data_folder', "sales_daily.csv"), index=False)

print("Data generated: stores.csv, products.csv, sales_daily.csv")