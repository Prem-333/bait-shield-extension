import joblib
from sklearn.ensemble import RandomForestClassifier
X_train = [
    [25, 0, 1, 0],
    [35, 0, 1, 0], 
    [80, 1, 1, 1], 
    [45, 0, 1, 1],  
    [20, 0, 0, 0], 
    [90, 0, 1, 1]  
]

y_train = [0, 0, 1, 1, 0, 1]
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
joblib.dump(model, 'phishing_model.joblib')

print("Model training complete and saved to phishing_model.joblib")