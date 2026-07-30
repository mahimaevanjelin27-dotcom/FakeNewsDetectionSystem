CITS5970

# 📰 Fake News Detection System using Machine Learning

## 📌 Project Overview

The **Fake News Detection System** is a Machine Learning-based web application that classifies news articles as **Real** or **Fake**. The project uses Natural Language Processing (NLP) techniques to preprocess text and a trained Machine Learning model to make predictions. The application is built using **Python** and **Streamlit**, providing an interactive and user-friendly interface.

---

## 🎯 Objectives

* Detect whether a news article is Real or Fake.
* Apply Natural Language Processing (NLP) for text preprocessing.
* Build a Machine Learning classification model.
* Provide an easy-to-use web interface using Streamlit.

---

## ✨ Features

* 📰 Detects Real and Fake news articles.
* ⚡ Real-time prediction.
* 📝 Large text input area.
* 📚 Sample Real and Fake news examples.
* 🎨 Modern and responsive Streamlit UI.
* 📊 Machine Learning-based classification.
* 💻 Easy to use and beginner-friendly.

---

## 🛠 Technologies Used

| Technology                    | Purpose                   |
| ----------------------------- | ------------------------- |
| Python                        | Programming Language      |
| Streamlit                     | Web Application Framework |
| Scikit-learn                  | Machine Learning          |
| Pandas                        | Data Processing           |
| Joblib                        | Model Serialization       |
| TF-IDF Vectorizer             | Text Feature Extraction   |
| Passive Aggressive Classifier | News Classification Model |

---

## 📂 Project Structure

```text
FakeNewsDetectionSystem/
│
├── app.py
├── train_model.py
├── fake_news_model.pkl
├── vectorizer.pkl
├── requirements.txt
├── README.md
├── dataset/
│   └── news.csv
├── screenshots/
│   ├── home_page.png
│   ├── real_prediction.png
│   └── fake_prediction.png
└── .gitignore
```

---

## ⚙ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/FakeNewsDetectionSystem.git
```

### 2️⃣ Open the Project

```bash
cd FakeNewsDetectionSystem
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Train the Model

```bash
python train_model.py
```

### 5️⃣ Run the Streamlit App

```bash
streamlit run app.py
```

or

```bash
python -m streamlit run app.py
```

---

## 📊 Machine Learning Workflow

1. Load Dataset
2. Clean and Preprocess Text
3. Convert Text using TF-IDF Vectorizer
4. Train Passive Aggressive Classifier
5. Save Model and Vectorizer
6. Load Model in Streamlit
7. Predict Real or Fake News

---

## 📷 Screenshots

### 🏠 Home Page

*Add a screenshot here.*

---

### ✅ Real News Prediction

*Add a screenshot here.*

---

### ❌ Fake News Prediction

*Add a screenshot here.*

---

## 🚀 Future Enhancements

* 🤖 Deep Learning (LSTM/BERT) implementation.
* 🌐 Live news URL verification.
* 📈 Prediction confidence percentage.
* 📰 News source credibility analysis.
* 📊 Dashboard with prediction history.
* ☁ Deploy on Streamlit Community Cloud.
* 🌙 Dark Mode support.
* 📱 Mobile-friendly interface.
* 🌍 Multi-language news detection.

---

## 📈 Project Outcome

This project demonstrates the application of Machine Learning and Natural Language Processing for fake news detection. It provides a practical example of text classification while showcasing skills in Python, Streamlit, Scikit-learn, and UI development.

---

## 👩‍💻 Author

**Mahima Evanjelin**

B.Tech Student | Machine Learning Enthusiast

GitHub: https://github.com/mahimaevanjelin27
## 🌐 Live Demo

🔗 [Click here to view the live app]https://fakenewsdetectionsystem-z5fw4qkzjmgwl9d6ea7a29.streamlit.app/

---

## ⭐ If you found this project helpful

Please consider giving this repository a ⭐ on GitHub.

