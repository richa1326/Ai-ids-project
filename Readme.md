# 🛡️ AI-Based Intrusion Detection System (IDS)

An AI-powered Intrusion Detection System that classifies network activity as **normal or malicious** using Machine Learning.  
The project also includes an interactive web interface built using Streamlit for real-time prediction and demonstration.

---

## 📌 Project Overview

Cybersecurity is a critical concern in modern networks. Traditional rule-based IDS systems struggle to detect new and evolving attacks.

This project uses **Machine Learning (Random Forest Classifier)** to analyze network traffic patterns and predict whether an activity is normal or an intrusion (attack).

A **Streamlit web application** is integrated to make the system interactive and easy to use.

---

## 🎯 Objectives

- Detect malicious network activity using AI/ML
- Build a predictive model for intrusion detection
- Provide a user-friendly web interface for real-time predictions
- Improve accuracy compared to traditional rule-based systems

---

## 🧠 Machine Learning Approach

### 🔹 Algorithm Used:
- Random Forest Classifier

### 🔹 Why Random Forest?
- High accuracy on structured/tabular data
- Handles non-linear relationships well
- Reduces overfitting using ensemble learning
- Works efficiently on large datasets

---

## 📊 Dataset

The model is trained on a network intrusion dataset (such as KDD Cup 99 / NSL-KDD / CICIDS).

### Features include:
- Duration of connection
- Protocol type (TCP/UDP/ICMP)
- Source bytes
- Destination bytes
- Login attempts
- Network behavior statistics

### Output label:
- Normal
- Attack (various types)

---

## ⚙️ Workflow
Data Collection → Data Preprocessing → Feature Encoding → Train-Test Split → Model Training → Evaluation → Deployment (Streamlit App)


---

## 🧹 Data Preprocessing

- Handling categorical variables using Label Encoding
- Cleaning and structuring dataset
- Feature selection
- Splitting data into training and testing sets

---

## 📈 Model Evaluation

The model is evaluated using:

- Accuracy Score
- Confusion Matrix
- Precision, Recall, F1-score

These metrics ensure the reliability of the intrusion detection system.

---

## 🖥️ Web Interface (Streamlit)

The project includes a web-based dashboard built using Streamlit.

### Features:
- Upload network data (CSV)
- Input values manually for prediction
- Real-time classification (Normal / Attack)
- Simple and interactive UI

---

## 🚀 Tech Stack

- Python 🐍
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit

---

## 📂 Project Structure
AI-IDS-Project/
│
├── app.py # Streamlit web application
├── train.py # Model training script
├── preprocess.py # Data preprocessing steps
├── model.pkl # Saved trained model
├── requirements.txt # Dependencies
├── README.md # Project documentation
└── dataset/ # Dataset files (optional)


---

## ▶️ How to Run This Project

### 1. Clone the repository
```bash
git clone https://github.com/your-username/ai-ids-project.git
cd ai-ids-project

pip install -r requirements.txt

streamlit run app.py

📊 Model Output Example
Input: Network traffic features
Output:
✅ Normal Traffic
⚠️ Intrusion Detected (Attack)

💡 Key Learnings
Machine Learning applied to cybersecurity
End-to-end ML pipeline development
Model evaluation techniques
Deployment of ML models using Streamlit
Real-world intrusion detection concepts


🔐 Future Improvements
Add Deep Learning model (LSTM/Autoencoders)
Real-time packet capture integration
Cloud deployment (AWS / Azure)
Improve multi-class attack detection
Add alert system (email/SMS notifications)

👨‍💻 Author

Richa Sharma
B.Tech Student | Cyber Security & AI Enthusiast

