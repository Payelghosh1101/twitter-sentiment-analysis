# 🚀 Twitter Sentiment Analysis Web App

A Machine Learning–powered web application that analyzes the sentiment of Twitter text (Positive, Negative, or Neutral) using Natural Language Processing and Logistic Regression. Built with Django for real-time predictions through a clean web interface.

---

## 📌 Project Overview

Social media platforms generate massive amounts of user opinions daily. This project classifies Twitter text sentiment automatically, helping businesses, researchers, and analysts understand public opinion in real time.

Users can enter any tweet or text and instantly receive a sentiment prediction.

---

## ✨ Features

* 🔍 Real-time sentiment prediction
* 🧠 Machine Learning–based classification
* 🌐 Interactive web interface using Django
* 📝 Text preprocessing with NLP techniques
* ⚡ Fast predictions using a trained model
* 📊 Model comparison included

---

## 🧠 Machine Learning Model

### Primary Model

* **Algorithm:** Logistic Regression
* **Feature Extraction:** TF-IDF Vectorization
* **Training Data:** Social media sentiment dataset
* **Test Accuracy:** **82.88%**

---

## 📊 Model Performance Comparison

| Model               | Accuracy | Precision | Recall | F1 Score |
| ------------------- | -------- | --------- | ------ | -------- |
| Logistic Regression | 0.8288   | 0.8339    | 0.8288 | 0.8290   |
| Random Forest       | 0.8160   | 0.8241    | 0.8160 | 0.8158   |
| Naive Bayes         | 0.7775   | 0.8198    | 0.7775 | 0.7736   |

---

## 🛠 Tech Stack

### Backend

* Python
* Django Web Framework

### Machine Learning

* Scikit-learn
* TF-IDF Vectorization
* Logistic Regression

### Data Processing

* Pandas
* NLTK

### Model Deployment

* Joblib (Model Serialization)

---

## 📁 Model Files

* `logistic_regression.pkl` — Trained sentiment classification model
* `vectorizer.pkl` — TF-IDF text vectorizer

---

## 📂 Project Structure

```
twitter-sentiment-analysis/
│
├── manage.py
├── sentiment_app/
│   ├── models/
│   ├── views.py
│   ├── urls.py
│   └── templates/
│
├── static/
├── logistic_regression.pkl
├── vectorizer.pkl
├── requirements.txt
└── README.md
```

---

## ▶️ How to Run the Project Locally

### 1️⃣ Clone the Repository

```
git clone https://github.com/Payelghosh1101/twitter-sentiment-analysis.git
cd twitter-sentiment-analysis
```

---

### 2️⃣ Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 4️⃣ Apply Database Migrations

```
python manage.py migrate
```

---

### 5️⃣ Run the Development Server

```
python manage.py runserver
```

---

### 6️⃣ Open in Browser

👉 http://127.0.0.1:8000/

---

## 📷 Application Preview

(Add screenshots here after uploading images)

```
![Home Page](screenshots/home.png)
![Prediction Result](screenshots/result.png)
```

---

## 🌐 Use Cases

* Social media monitoring
* Brand reputation analysis
* Customer feedback evaluation
* Market research
* Public opinion tracking

---

## 🚀 Future Improvements

* Deep Learning models (LSTM, BERT)
* Real-time Twitter API integration
* REST API for external applications
* Cloud deployment
* Multi-language support

---

## 👩‍💻 Author

**Payel Ghosh**

GitHub: https://github.com/Payelghosh1101

---

## ⭐ If you found this project helpful, consider giving it a star!
