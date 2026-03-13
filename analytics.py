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
    
    # Calculate average spend for each cluster to rank them
    cluster_means = profiles.groupby('Cluster')['TotalSpend'].mean().sort_values()
    
    # Create a mapping from cluster ID to meaningful labels based on average spend rank
    # 0: Standard, 1: Premium, 2: VIP
    rank_mapping = {
        cluster_means.index[0]: '[REG] Standard',
        cluster_means.index[1]: '[PREM] Premium',
        cluster_means.index[2]: '[VIP] VIP'
    }
    
    profiles['Segment'] = profiles['Cluster'].map(rank_mapping)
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
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def forecast_revenue(df):
    """Simple linear trend forecasting for next 7 days."""
    df['DateOnly'] = df['TransactionDate'].dt.date
    daily_rev = df.groupby('DateOnly')['Price'].sum().reset_index()
    daily_rev['DayIndex'] = range(len(daily_rev))
    
    X = daily_rev[['DayIndex']].values
    y = daily_rev['Price'].values
    
    from sklearn.linear_model import LinearRegression
    model = LinearRegression()
    if len(X) > 1:
        model.fit(X, y)
        
        # Predict next 7 days
        next_days = pd.DataFrame({
            'DayIndex': range(len(daily_rev), len(daily_rev) + 7)
        })
        predictions = model.predict(next_days[['DayIndex']].values)
        
        # Create dates for predictions
        last_date = daily_rev['DateOnly'].max()
        pred_dates = [last_date + pd.Timedelta(days=i) for i in range(1, 8)]
        
        forecast_df = pd.DataFrame({
            'Date': pred_dates,
            'PredictedRevenue': predictions
        })
        return forecast_df
    return pd.DataFrame()

def predict_clv(profiles):
    """Simple CLV estimation based on Spend, Frequency and Rating."""
    # CLV formula: (Avg Spend * Frequency) * (1 + Rating/10) - simple proxy
    profiles['Estimated_CLV'] = profiles.apply(
        lambda x: (x['TotalSpend'] / max(1, x['VisitCount'])) * x['VisitCount'] * (1 + x['AvgRating']/10),
        axis=1
    )
    return profiles

def predict_next_product(df):
    # Features (X): Price, Labels (y): Product name
    X = df[['Price']].values
    y = df['Product'].values
    
    # Initialize and train the Decision Tree 
    clf = DecisionTreeClassifier(random_state=42)
    clf.fit(X, y)
    
    return clf

def evaluate_predictive_model(df):
    """Returns the trained model and its accuracy score on a test set."""
    X = df[['Price']].values
    y = df['Product'].values
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    clf = DecisionTreeClassifier(random_state=42)
    clf.fit(X_train, y_train)
    
    y_pred = clf.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    return clf, accuracy