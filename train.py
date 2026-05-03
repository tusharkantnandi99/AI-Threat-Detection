import numpy as np
from sklearn.ensemble import IsolationForest
import joblib

normal = np.random.normal(loc=100, scale=20, size=(900, 4))
anomalies = np.random.normal(loc=1000, scale=100, size=(100, 4))

X = np.vstack([normal, anomalies])

model = IsolationForest(contamination=0.1, random_state=42)
model.fit(X)

joblib.dump(model, "model.pkl")

print("Advanced model trained successfully!")
