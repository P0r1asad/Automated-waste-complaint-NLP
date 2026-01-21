\# Automated Waste Management Complaint Analysis using NLP



\## 📌 Project Overview

This project implements a Natural Language Processing (NLP) based system to automatically analyze and classify waste management complaints submitted by citizens. The goal is to reduce manual effort, identify urgent issues quickly, and assist municipal authorities in taking timely action.



The system classifies complaints into waste-related categories, predicts sentiment, and determines urgency based on complaint text.



---



\## 🎯 Objectives

\- Automate classification of waste management complaints  

\- Identify the sentiment of complaints (Positive / Negative)  

\- Detect urgency level of complaints  

\- Improve response efficiency for municipal authorities  



---



\## 🗂️ Dataset

\- Format: CSV (`complaints.csv`)

\- Contains citizen-written complaints

\- Columns:

&nbsp; - `Complaint\_ID`

&nbsp; - `Complaint\_Text`

&nbsp; - `Category`

&nbsp; - `Sentiment`

&nbsp; - `Urgency`



---



\## 🧠 Categories Covered

\- Garbage Collection  

\- Overflowing Bin  

\- Illegal Dumping  

\- Sanitation  



---



\## ⚙️ Technologies Used

\- \*\*Python\*\*

\- \*\*Jupyter Notebook\*\*

\- \*\*Pandas \& NumPy\*\*

\- \*\*Scikit-learn\*\*

\- \*\*NLTK\*\*

\- \*\*Matplotlib\*\*



---



\## 🛠️ Methodology

1\. Text preprocessing (lowercasing, cleaning, stopword removal)

2\. Feature extraction using \*\*TF-IDF\*\*

3\. Category classification using \*\*Multinomial Naive Bayes\*\*

4\. Sentiment analysis using \*\*Logistic Regression\*\*

5\. Model evaluation using:

&nbsp;  - Accuracy

&nbsp;  - Precision, Recall, F1-score

&nbsp;  - Confusion Matrix

6\. Visualization of category distribution using bar charts



---



\## 📊 Results

\- Achieved good classification accuracy on the dataset

\- Confusion matrix used to analyze misclassifications

\- Category distribution visualized to understand data balance



---



\## 🚀 Key Features

\- Separate models for category classification and sentiment analysis

\- User-defined complaint input for prediction

\- Automatic dataset update with duplicate checking

\- Clear evaluation and visualization



---



\## ▶️ How to Run

1\. Clone the repository

2\. Open `waste\_complaint\_model.ipynb`

3\. Ensure `complaints.csv` is in the same folder

4\. Run all cells sequentially

5\. Enter a complaint when prompted to get predictions



---



\## 🔮 Future Enhancements

\- Increase dataset size for better performance

\- Use deep learning models (LSTM / BERT)

\- Deploy as a web application using Streamlit

\- Support multilingual complaints



---



\## 📎 GitHub Repository

This project is fully version-controlled using Git and hosted on GitHub.



