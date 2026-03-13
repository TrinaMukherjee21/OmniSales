import pandas as pd
import random
from datetime import datetime, timedelta
import numpy as np

def generate_realistic_data(output_file='retail_data.csv', num_records=5000):
    # Product catalogs by category
    catalogs = {
        'Electronics': [
            ('Laptop Pro', 1200.0, 2500.0),
            ('Smartphone X', 800.0, 1500.0),
            ('Wireless Earbuds', 150.0, 300.0),
            ('Smartwatch Series 5', 250.0, 500.0),
            ('4K Monitor', 300.0, 800.0)
        ],
        'Clothing': [
            ('Designer Jeans', 60.0, 150.0),
            ('Cotton T-Shirt', 15.0, 40.0),
            ('Winter Jacket', 100.0, 350.0),
            ('Running Sneakers', 80.0, 200.0),
            ('Formal Dress', 120.0, 400.0)
        ],
        'Groceries': [
            ('Organic Milk', 4.0, 8.0),
            ('Artisan Bread', 3.0, 7.0),
            ('Free-Range Eggs', 5.0, 9.0),
            ('Craft Coffee Beans', 15.0, 30.0),
            ('Oatmeal Cereal', 4.0, 10.0)
        ]
    }

    payments = ['Credit Card', 'Cash', 'UPI', 'Net Banking']
    genders = ['Male', 'Female', 'Other']

    # Create 500 distinct customers with specific 'personas'
    customers = []
    for cid in range(1001, 1501):
        persona = random.choice(['Tech Enthusiast', 'Everyday Shopper', 'Fashionista', 'General'])
        customers.append({'id': cid, 'persona': persona, 'gender': random.choice(genders)})

    data = []
    # Generate transactions ending "Today"
    end_date = datetime.now()
    start_date = end_date - timedelta(days=120)

    for i in range(num_records):
        cust = random.choice(customers)
        
        if cust['persona'] == 'Tech Enthusiast':
            category = random.choices(['Electronics', 'Groceries', 'Clothing'], weights=[0.7, 0.2, 0.1])[0]
            rating = random.randint(3, 5)
        elif cust['persona'] == 'Everyday Shopper':
            category = random.choices(['Groceries', 'Clothing', 'Electronics'], weights=[0.8, 0.15, 0.05])[0]
            rating = random.randint(4, 5)
        elif cust['persona'] == 'Fashionista':
            category = random.choices(['Clothing', 'Groceries', 'Electronics'], weights=[0.7, 0.2, 0.1])[0]
            rating = random.randint(2, 5)
        else:
            category = random.choice(list(catalogs.keys()))
            rating = random.randint(1, 5)
            
        prod_tuple = random.choice(catalogs[category])
        product_name = prod_tuple[0]
        price = round(random.uniform(prod_tuple[1], prod_tuple[2]), 2)
        
        # Date selection within the range
        days_diff = (end_date - start_date).days
        txn_date = start_date + timedelta(days=random.randint(0, days_diff))
        
        data.append([
            cust['id'], 
            cust['gender'],
            product_name, 
            category,
            random.choice(payments),
            price, 
            rating, 
            txn_date
        ])

    df = pd.DataFrame(data, columns=['CustomerID', 'Gender', 'Product', 'Category', 'PaymentMode', 'Price', 'Rating', 'TransactionDate'])

    # Add market basket patterns 
    for i in range(len(df)):
        if df.iloc[i]['Product'] == 'Laptop Pro' and random.random() > 0.5:
            data.append([
                df.iloc[i]['CustomerID'],
                df.iloc[i]['Gender'],
                '4K Monitor',
                'Electronics',
                df.iloc[i]['PaymentMode'],
                round(random.uniform(300.0, 800.0), 2),
                df.iloc[i]['Rating'],
                df.iloc[i]['TransactionDate']
            ])

    df = pd.DataFrame(data, columns=['CustomerID', 'Gender', 'Product', 'Category', 'PaymentMode', 'Price', 'Rating', 'TransactionDate'])
    df = df.sort_values('TransactionDate')
    df.to_csv(output_file, index=False)
    return len(df)

if __name__ == "__main__":
    count = generate_realistic_data()
    print(f"OmniSales Database Updated: {count} realistic records created ending today.")