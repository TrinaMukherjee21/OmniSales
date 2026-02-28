import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score
from sklearn.tree import DecisionTreeClassifier

def get_performance_metrics(df):
    # Prepare features and target
    X = df[['Price']].values
    y = df['Product'].values
    
    # Split data: 80% for training, 20% for testing [cite: 19, 22]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Initialize and train Decision Tree 
    clf = DecisionTreeClassifier()
    clf.fit(X_train, y_train)
    
    # Make predictions on the test set
    predictions = clf.predict(X_test)
    
    # Calculate metrics [cite: 23]
    metrics = {
        "Accuracy": round(accuracy_score(y_test, predictions) * 100, 2),
        "Precision": round(precision_score(y_test, predictions, average='macro', zero_division=0) * 100, 2),
        "Recall": round(recall_score(y_test, predictions, average='macro', zero_division=0) * 100, 2)
    }
    
    return metrics