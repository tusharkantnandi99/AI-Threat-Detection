from flask import Flask, request, jsonify
import sys
import os
import pandas as pd

sys.path.append(os.path.abspath("../model"))
from detect import predict

app = Flask(__name__)

data_store = []

@app.route("/")
def home():
    return "AI Threat Detection API Running"

@app.route("/predict", methods=["POST"])
def detect_route():
    data = request.json["data"]
    result = predict(data)

    entry = {
        "data": data,
        "result": result
    }

    data_store.append(entry)

    return jsonify({"result": result})

@app.route("/data", methods=["GET"])
def get_data():
    return jsonify(data_store[-50:])

@app.route("/download", methods=["GET"])
def download():
    df = pd.DataFrame(data_store)
    df.to_csv("logs.csv", index=False)
    return {"message": "Logs saved"}

if __name__ == "__main__":
    app.run(debug=True)
