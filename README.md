# 📧 Spam Mail Detection Web App

## 📌 Overview

This project is a machine learning-based **Spam Mail Detection Web Application** that classifies emails as **Spam** or **Ham (Not Spam)** using Natural Language Processing (NLP).

It provides a simple web interface where users can input email text and get real-time predictions.

---

## 🛠️ Tech Stack

* Python
* Flask (Web Framework)
* NumPy
* Pandas
* Scikit-learn
* TF-IDF Vectorizer
* Logistic Regression

---

## 🌐 Features

* User-friendly web interface
* Real-time spam detection
* NLP-based text processing
* High accuracy (~98%)

---

## 📂 Project Structure

```id="ui1"
CleanInbox.py        # ML model + Flask app
templates/
   └── index.html   # Frontend UI
mail_data.csv       # Dataset
requirements.txt
.gitignore
README.md
```

---

## 📊 Dataset

This project uses a dataset from Kaggle.

* Dataset: SMS Spam Collection
* Size: ~6000 labeled emails

Labels:

* Spam → 0
* Ham → 1

📥 Download from:
https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset

After downloading:

* Rename to `mail_data.csv`
* Place it in project root folder

---

## ⚙️ How It Works

1. Data cleaning (handling missing values)
2. Label encoding (spam → 0, ham → 1)
3. Text converted using TF-IDF vectorization
4. Logistic Regression model is trained
5. User input is classified via web interface

---

## 🚀 Run the Project

1. Install dependencies:

```id="ui2"
pip install -r requirements.txt
```

2. Run the app:

```id="ui3"
python CleanInbox.py
```

3. Open browser:

```id="ui4"
http://127.0.0.1:5000
```

---

## 🧠 Example

Input:

```id="ui5"
"Congratulations! You have won a free prize."
```

Output:

```id="ui6"
Spam Mail ❌
```

---

## ⚠️ Important Notes

* Make sure `mail_data.csv` is present in project folder
* Model is trained at runtime (no pre-trained file required)

---

## 👨‍💻 Author

Anshu Singh
