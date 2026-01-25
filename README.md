# Automated Waste Management Complaint Analysis using NLP

This project implements an NLP-based system to automatically analyze and classify waste management complaints.

## Features
- Complaint category classification using TF-IDF + Naive Bayes
- Sentiment analysis using Logistic Regression
- Rule-based urgency detection
- Automatic dataset update with new complaints

## Dataset
- The dataset consists of approximately **300+ waste management complaints**
- Categories include:
  - Garbage Collection
  - Illegal Dumping
  - Overflowing Bin
  - Sanitation
- The dataset was expanded to improve multi-class category classification performance

## Technologies Used
- Python
- Pandas, NumPy
- Scikit-learn
- NLTK
- Jupyter / Google Colab

## How to Run
1. Upload the dataset (`complaints_310.csv`)
2. Open `waste_complaint_model.ipynb`
3. Run all cells
4. Enter a complaint to get predictions

## Notes
- The model uses TF-IDF with n-grams for improved phrase-level understanding
- Sarcasm detection is a known limitation
