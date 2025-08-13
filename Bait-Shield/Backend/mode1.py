import joblib
import whois
from datetime import datetime
import requests
from bs4 import BeautifulSoup

try:
    model = joblib.load('phishing_model.joblib')
except FileNotFoundError:
    print("Model file not found! Please run train_model.py first.")
    model = None

def extract_url_features(url: str):
    """Extracts features from a given URL."""
    features = []
    
    features.append(len(url))
    
    features.append(1 if '@' in url else 0)
    
    features.append(1 if '-' in url else 0)

    sensitive_keywords = ['login', 'secure', 'bank', 'account', 'update', 'password']
    has_keyword = any(keyword in url.lower() for keyword in sensitive_keywords)
    features.append(1 if has_keyword else 0)

    return [features]

def get_prediction(url: str):
    """Gets a safety prediction for a given URL."""
    if not model:
        return "model_not_found"
        
    try:
        features = extract_url_features(url)
        prediction = model.predict(features)

        if prediction[0] == 1:
            return "unsafe"
        else:
            return "safe"
            
    except Exception as e:
        print(f"Error during prediction: {e}")
        return "error"