import pandas as pd
import random
from datetime import datetime, timedelta

# Expanded attributes for professional versatility
products = ['Milk', 'Bread', 'Eggs', 'Cereal', 'Coffee', 'Sugar', 'Butter']
categories = ['Dairy', 'Bakery', 'Dairy', 'Grains', 'Beverage', 'Pantry', 'Dairy']
payments = ['Credit Card', 'Cash', 'UPI', 'Net Banking']
genders = ['Male', 'Female', 'Other']

data = []
for i in range(1, 301): # Increased row count for better AI training
    customer_id = random.randint(1001, 1050)
    prod_idx = random.randint(0, len(products) - 1)
    price = round(random.uniform(2.0, 50.0), 2)
    date = datetime(2025, 1, 1) + timedelta(days=random.randint(0, 60))
    
    data.append([
        customer_id, 
        random.choice(genders),
        products[prod_idx], 
        categories[prod_idx],
        random.choice(payments),
        price, 
        random.randint(1, 5), # Customer Rating
        date
    ])

df = pd.DataFrame(data, columns=['CustomerID', 'Gender', 'Product', 'Category', 'PaymentMode', 'Price', 'Rating', 'TransactionDate'])
df.to_csv('retail_data.csv', index=False)
print("OmniSales Database Updated: 300 versatile records created.")