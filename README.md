# Automated Waste Management Complaint Analysis using NLP

## 📌 Project Overview
This project presents an automated system for analyzing waste management complaints submitted by citizens. Using Natural Language Processing (NLP) techniques and machine learning models, the system classifies complaints into relevant categories, detects sentiment, and determines urgency levels to assist municipal authorities in prioritizing responses.

---

## 🎯 Objectives
- Automate classification of waste-related complaints
- Identify sentiment associated with complaints
- Detect urgency to help prioritize critical issues
- Provide an interactive interface for real-time analysis

---

## ⚙️ Technologies Used
- Python
- Natural Language Processing (NLP)
- TF-IDF Vectorization
- Multinomial Naive Bayes (Category Classification)
- Logistic Regression (Sentiment Analysis)
- Streamlit (Dashboard Interface)
- Scikit-learn
- NLTK
- GitHub (Version Control)

---

## 🧠 System Functionality
The system performs the following tasks:
- **Text Preprocessing**: Cleaning, tokenization, stopword removal
- **Category Classification**: Identifies complaint type (e.g., Garbage Collection, Illegal Dumping, Overflowing Bin, Sanitation)
- **Sentiment Analysis**: Classifies sentiment as Positive or Negative
- **Urgency Detection**: Determines urgency level (Low / Medium / High) using rule-based logic

---

## 📊 Dataset
The dataset consists of labeled waste management complaints used to train and evaluate the NLP models. It includes complaint text, category labels, sentiment labels, and urgency indicators.

---

## 🖥️ Streamlit Dashboard
An interactive Streamlit-based dashboard is implemented to provide real-time complaint analysis without requiring programming knowledge.

### Dashboard Capabilities
- Accepts complaint text as user input
- Displays predicted complaint category
- Displays sentiment (Positive / Negative)
- Displays urgency level (Low / Medium / High)

This dashboard functions as an **operational interface**, enabling non-technical users to interact with the trained models easily.

---

## ▶️ How to Run the Dashboard Locally

### Step 1: Install dependencies
```bash
pip install streamlit pandas scikit-learn nltk joblib

**### Step 2: Run the Streamlit application**
```bash
streamlit run app.py

**Step 3: Use the Dashboard**
Once the application starts, open the local URL shown in the terminal (usually http://localhost:8501) and enter a waste management complaint in the input box.
