import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# For reproducible data
random.seed(42)
np.random.seed(42)

# -----------------------------
# 1. CREATE FOLDERS
# -----------------------------

import os

os.makedirs("../data/raw", exist_ok=True)


# -----------------------------
# 2. CREATE BRANCH DATA
# -----------------------------

branches = []

cities = [
    ("Pune", "West"),
    ("Mumbai", "West"),
    ("Delhi", "North"),
    ("Bangalore", "South"),
    ("Hyderabad", "South"),
    ("Chennai", "South"),
    ("Kolkata", "East"),
    ("Ahmedabad", "West"),
    ("Jaipur", "North"),
    ("Lucknow", "North")
]

for i in range(20):

    city, region = cities[i % len(cities)]

    branches.append({
        "Branch_ID": f"B{i+1:03}",
        "Branch_Name": f"{city} Branch {i//len(cities)+1}",
        "City": city,
        "Region": region
    })

branches_df = pd.DataFrame(branches)


# -----------------------------
# 3. CREATE CUSTOMER DATA
# -----------------------------

customers = []

customer_cities = [
    "Pune",
    "Mumbai",
    "Delhi",
    "Bangalore",
    "Hyderabad",
    "Chennai",
    "Kolkata",
    "Ahmedabad"
]

for i in range(1000):

    customers.append({
        "Customer_ID": f"C{i+1:04}",
        "Customer_Name": f"Customer_{i+1}",
        "Age": random.randint(18, 70),
        "City": random.choice(customer_cities),
        "Customer_Type": random.choice(
            ["Regular", "Premium", "Corporate"]
        )
    })

customers_df = pd.DataFrame(customers)


# -----------------------------
# 4. CREATE EMPLOYEE DATA
# -----------------------------

employees = []

roles = [
    "Sales Executive",
    "Cashier",
    "Store Manager",
    "Finance Executive"
]

departments = [
    "Sales",
    "Finance",
    "Operations"
]

for i in range(100):

    employees.append({
        "Employee_ID": f"E{i+1:03}",
        "Employee_Name": f"Employee_{i+1}",
        "Department": random.choice(departments),
        "Branch_ID": random.choice(branches_df["Branch_ID"]),
        "Role": random.choice(roles)
    })

employees_df = pd.DataFrame(employees)


# -----------------------------
# 5. CREATE PRODUCT DATA
# -----------------------------

products = []

product_names = [
    "Laptop",
    "Smartphone",
    "Monitor",
    "Printer",
    "Keyboard",
    "Mouse",
    "Tablet",
    "Headphones",
    "Smartwatch",
    "Camera"
]

categories = [
    "Electronics",
    "Accessories",
    "Computer",
    "Mobile"
]

for i in range(100):

    products.append({
        "Product_ID": f"P{i+1:03}",
        "Product_Name": random.choice(product_names),
        "Category": random.choice(categories),
        "Price": random.randint(500, 150000)
    })

products_df = pd.DataFrame(products)


# -----------------------------
# 6. CREATE TRANSACTIONS
# -----------------------------

transactions = []

start_date = datetime(2026, 1, 1)

payment_methods = [
    "UPI",
    "Credit Card",
    "Debit Card",
    "Cash",
    "Net Banking"
]

transaction_types = [
    "Sale",
    "Sale",
    "Sale",
    "Refund"
]

statuses = [
    "Completed",
    "Completed",
    "Completed",
    "Pending"
]

for i in range(50000):

    date = start_date + timedelta(
        days=random.randint(0, 364)
    )

    hour = random.randint(0, 23)
    minute = random.randint(0, 59)

    transaction_time = datetime(
        date.year,
        date.month,
        date.day,
        hour,
        minute
    )

    product = products_df.sample(1).iloc[0]

    # Normal transaction amount
    amount = round(
        product["Price"] * random.uniform(0.8, 1.2),
        2
    )

    transaction_type = random.choice(transaction_types)

    refund_amount = 0

    if transaction_type == "Refund":
        refund_amount = round(
            amount * random.uniform(0.1, 1.0),
            2
        )

    transactions.append({
        "Transaction_ID": f"TXN{i+1:06}",
        "Date": transaction_time.date(),
        "Time": transaction_time.time(),
        "Customer_ID": random.choice(
            customers_df["Customer_ID"].tolist()
        ),
        "Employee_ID": random.choice(
            employees_df["Employee_ID"].tolist()
        ),
        "Branch_ID": random.choice(
            branches_df["Branch_ID"].tolist()
        ),
        "Product_ID": product["Product_ID"],
        "Amount": amount,
        "Payment_Method": random.choice(payment_methods),
        "Transaction_Type": transaction_type,
        "Refund_Amount": refund_amount,
        "Device_ID": f"D{random.randint(1, 500):04}",
        "Status": random.choice(statuses)
    })


transactions_df = pd.DataFrame(transactions)


# -----------------------------
# 7. ADD SUSPICIOUS TRANSACTIONS
# -----------------------------

# High-value transactions

high_value_indices = random.sample(
    range(len(transactions_df)),
    300
)

transactions_df.loc[
    high_value_indices,
    "Amount"
] = np.random.uniform(
    100000,
    500000,
    len(high_value_indices)
)


# Late-night transactions

late_indices = random.sample(
    range(len(transactions_df)),
    300
)

transactions_df.loc[
    late_indices,
    "Time"
] = [
    datetime(
        2026,
        1,
        1,
        random.randint(0, 5),
        random.randint(0, 59)
    ).time()
    for _ in late_indices
]


# Large refunds

refund_indices = random.sample(
    range(len(transactions_df)),
    200
)

transactions_df.loc[
    refund_indices,
    "Transaction_Type"
] = "Refund"

transactions_df.loc[
    refund_indices,
    "Refund_Amount"
] = transactions_df.loc[
    refund_indices,
    "Amount"
] * np.random.uniform(
    0.8,
    1.0,
    len(refund_indices)
)


# -----------------------------
# 8. CREATE DUPLICATE TRANSACTIONS
# -----------------------------

duplicate_rows = transactions_df.sample(
    100,
    random_state=42
)

transactions_df = pd.concat(
    [transactions_df, duplicate_rows],
    ignore_index=True
)


# -----------------------------
# 9. SAVE FILES
# -----------------------------

branches_df.to_csv(
    "../data/raw/branches.csv",
    index=False
)

customers_df.to_csv(
    "../data/raw/customers.csv",
    index=False
)

employees_df.to_csv(
    "../data/raw/employees.csv",
    index=False
)

products_df.to_csv(
    "../data/raw/products.csv",
    index=False
)

transactions_df.to_csv(
    "../data/raw/transactions.csv",
    index=False
)


print("DATASET CREATED SUCCESSFULLY!")
print()
print("Branches:", len(branches_df))
print("Customers:", len(customers_df))
print("Employees:", len(employees_df))
print("Products:", len(products_df))
print("Transactions:", len(transactions_df))