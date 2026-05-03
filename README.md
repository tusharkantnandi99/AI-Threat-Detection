# AI-Powered Adaptive Threat Detection System

A real-time AI cybersecurity project that detects anomalies in network traffic using machine learning.

## Features
- Real-time packet capture
- AI anomaly detection
- Flask backend
- Streamlit dashboard
- Live alerts
- Downloadable logs

## Run Instructions

1. Install dependencies:
pip install -r requirements.txt

2. Train model:
cd model
python train.py

3. Start backend:
cd backend
python app.py

4. Start sniffer:
python sniffer.py

5. Start dashboard:
cd frontend
python -m streamlit run dashboard.py
