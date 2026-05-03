import joblib
import numpy as np
import os

model_path = os.path.join(os.path.dirname(__file__), "model.pkl")
model = joblib.load(model_path)

def predict(data):
    data = np.array(data).reshape(1, -1)
    result = model.predict(data)
    return int(result[0])
