import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

# Load dataset
data = pd.read_csv("dataset.csv", header=None)
print(data.shape)
print(data.head())
print(X.shape)
print(y.shape)
y = data.iloc[:, 0]
X = data.iloc[:, 1:]
# First column = label (A/B/C/D/E)
y = data.iloc[:, 0]

# Remaining columns = landmark features
X = data.iloc[:, 1:]

# Split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print(f"Accuracy: {accuracy * 100:.2f}%")

# Save model
joblib.dump(model, "sign_model.pkl")

print("Model saved as sign_model.pkl")