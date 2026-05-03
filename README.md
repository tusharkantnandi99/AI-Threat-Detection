# 🛡️ AI-Powered Adaptive Threat Detection System

## 🚀 Overview
This project is a real-time AI-powered cybersecurity system designed to detect anomalies in network traffic using Machine Learning.

The system captures live network packets, extracts traffic features, analyzes them using an Isolation Forest anomaly detection model, and displays suspicious activity through an interactive dashboard.

This project combines:
- Artificial Intelligence
- Cybersecurity
- Real-time packet analysis
- Backend API development
- Data visualization

---

# 🔥 Features

✅ Real-time packet capture using Scapy  
✅ AI-based anomaly detection using Isolation Forest  
✅ Flask backend API  
✅ Interactive Streamlit dashboard  
✅ Live anomaly alerts  
✅ Downloadable traffic logs  
✅ Real-time graph visualization  

---

# 🧠 Tech Stack

| Technology--------Purpose
| Python--------> Core programming language
| Scikit-learn--> Machine Learning
| Flask---------> Backend API
| Streamlit-----> Frontend Dashboard
| Scapy---------> Packet Sniffing
| Pandas--------> Data Processing
| Matplotlib----> Visualization

---

# 📁 Project Structure

```bash
ai-threat-detection-pro/
│
├── backend/
│   ├── app.py
│   └── sniffer.py
│
├── frontend/
│   └── dashboard.py
│
├── model/
│   ├── train.py
│   ├── detect.py
│   └── model.pkl
│
├── utils/
│   └── feature_extractor.py
│
├── screenshots/
│   ├── dashboard.png
│   └── alerts.png
│
├── requirements.txt
└── README.md

⚙️ Installation
1️⃣ Clone Repository
git clone https://github.com/tusharkant99/ai-threat-detection-pro.git
2️⃣ Navigate to Project Folder
cd ai-threat-detection-pro
3️⃣ Install Dependencies
pip install -r requirements.txt
▶️ Running the Project
Step 1: Train the Machine Learning Model
        cd model
        python train.py

This creates:
        model.pkl

Step 2: Start Backend API
Open terminal:
        cd backend
        python app.py

Backend runs on:
http://127.0.0.1:5000


Step 3: Start Packet Sniffer
        ⚠️ Run VS Code / Terminal as Administrator
            python sniffer.py
This captures live network packets.


Step 4: Start Dashboard
Open another terminal:
        cd frontend
        python -m streamlit run dashboard.py


Dashboard opens at:
http://localhost:8501
🧪 Testing the System


Generate network traffic:
        ping google.com

The dashboard will:
Display live traffic
Detect anomalies
Show alerts
Update graphs in real time

💡 Future Improvements
Deep Learning (Autoencoder / LSTM)
Cloud Deployment (AWS / Azure)
Email/SMS Alerts
Real Cybersecurity Dataset Integration
Threat Classification
User Authentication


👨‍💻 Author
Tushar Kant Nandi

⭐ Conclusion

This project demonstrates how Artificial Intelligence can be integrated with Cybersecurity to build
a real-time adaptive threat detection system capable of monitoring network traffic
and identifying suspicious activities automatically.
