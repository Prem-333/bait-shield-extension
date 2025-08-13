import joblib
from sklearn.ensemble import RandomForestClassifier

# This is a highly simplified, dummy dataset.
# In a real project, you would have thousands of examples.
# Features: [URL Length, Has '@' Symbol, Has '-' Symbol, Has 'login' Keyword]
X_train = [
    [25, 0, 1, 0],  # normal-site.com
    [35, 0, 1, 0],  # another-good-one.com
    [80, 1, 1, 1],  # unsafe-site.com/login@123.php
    [45, 0, 1, 1],  # your-bank-login-portal.com
    [20, 0, 0, 0],  # short.com
    [90, 0, 1, 1]   # very-long-and-suspicious-url-with-login.com/secure
]

# Labels: 0 = Safe, 1 = Unsafe (Phishing)
y_train = [0, 0, 1, 1, 0, 1]

# Initialize and train the classifier
# A RandomForest is a good starting point.
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Save the trained model to a file
joblib.dump(model, 'phishing_model.joblib')

print("Model training complete and saved to phishing_model.joblib")