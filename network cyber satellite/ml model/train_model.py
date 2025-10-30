import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import joblib

df = pd.read_csv('../backend/satellite_cybersec_500rows.csv')

# Example: preprocess or encode if needed, e.g. encode categorical columns here
# df['feature'] = df['feature'].astype('category').cat.codes

X = df.drop('classification', axis=1)
y = df['classification']

# Split data: 80% train, 20% test, with stratification to keep class balance
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)

model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Evaluate on test set
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))

# Save the trained model
joblib.dump(model, 'model.pkl')
print("Model training completed and saved as model.pkl")
