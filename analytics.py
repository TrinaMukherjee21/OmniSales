import pandas as pd
from sklearn.cluster import KMeans
from sklearn.tree import DecisionTreeClassifier

def preprocess_data(file_path):
    df = pd.read_csv(file_path)
    df['TransactionDate'] = pd.to_datetime(df['TransactionDate'])
    
    # Advanced Profile: Including Ratings for better Clustering
    profiles = df.groupby('CustomerID').agg({
        'Price': 'sum',
        'Product': 'count',
        'Rating': 'mean'
    }).rename(columns={'Price': 'TotalSpend', 'Product': 'VisitCount', 'Rating': 'AvgRating'})
    
    return df, profiles

def segment_customers(profiles):
    # Professional K-Means Clustering
    kmeans = KMeans(n_clusters=3, n_init=10, random_state=42)
    profiles['Cluster'] = kmeans.fit_predict(profiles[['TotalSpend', 'VisitCount']])
    
    # Mapping to User-Friendly Labels
    def label_logic(row):
        if row['TotalSpend'] > profiles['TotalSpend'].mean(): return '💎 High-Value'
        if row['VisitCount'] < 2: return '⚠️ New/At-Risk'
        return '🛒 Regular'
    
    profiles['Segment'] = profiles.apply(label_logic, axis=1)
    return profiles

def get_bundles(df):
    # Group products by CustomerID to see their 'basket'
    baskets = df.groupby('CustomerID')['Product'].apply(list)
    patterns = {}
    
    for items in baskets:
        if len(items) > 1:
            # Create a sorted pair to avoid (Milk, Bread) vs (Bread, Milk) duplicates
            pair = tuple(sorted(set(items[:2]))) 
            patterns[pair] = patterns.get(pair, 0) + 1
            
    return patterns

    from sklearn.tree import DecisionTreeClassifier

def predict_next_product(df):
    # Features (X): Price, Labels (y): Product name [cite: 15]
    X = df[['Price']].values
    y = df['Product'].values
    
    # Initialize and train the Decision Tree 
    clf = DecisionTreeClassifier()
    clf.fit(X, y)
    
    return clf