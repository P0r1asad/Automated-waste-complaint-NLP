import streamlit as st
import joblib
import re
import nltk
from nltk.corpus import stopwords

nltk.download("stopwords")

# Load models
category_model = joblib.load("category_model.pkl")
sentiment_model = joblib.load("sentiment_model.pkl")

stop_words = set(stopwords.words("english"))

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", "", text)
    words = text.split()
    return " ".join([w for w in words if w not in stop_words])

def predict_urgency(text, sentiment):
    urgent_words = [
        "overflow", "health", "risk", "disease",
        "smell", "blocked", "danger", "mosquito"
    ]
    if any(word in text.lower() for word in urgent_words):
        return "High"
    if sentiment == "Positive":
        return "Low"
    return "Medium"

st.title("🗑️ Automated Waste Management Complaint Analysis")

complaint = st.text_area("Enter a waste management complaint:")

if st.button("Analyze Complaint"):
    if complaint.strip():
        cleaned = clean_text(complaint)
        category = category_model.predict([cleaned])[0]
        sentiment = sentiment_model.predict([cleaned])[0]
        urgency = predict_urgency(complaint, sentiment)

        st.subheader("🔍 Prediction Result")
        st.write("**Category:**", category)
        st.write("**Sentiment:**", sentiment)
        st.write("**Urgency:**", urgency)
    else:
        st.warning("Please enter a complaint")
