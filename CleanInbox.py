import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from flask import Flask, render_template, request

# =========================
# Load and prepare dataset
# =========================
mail_data = pd.read_csv("mail_data.csv")

# Replace null values
mail_data = mail_data.where(pd.notnull(mail_data), '')

# Encode labels
mail_data.loc[mail_data['Category'] == 'spam', 'Category'] = 0
mail_data.loc[mail_data['Category'] == 'ham', 'Category'] = 1

# Features and labels
X = mail_data['Message']
Y = mail_data['Category']

# Train-test split
X_train, X_test, Y_train, Y_test = train_test_split(
    X, Y, test_size=0.2, random_state=3
)

# Feature extraction
vectorizer = TfidfVectorizer(min_df=1, stop_words='english', lowercase=True)
X_train_features = vectorizer.fit_transform(X_train)
X_test_features = vectorizer.transform(X_test)

# Convert labels to int
Y_train = Y_train.astype('int')
Y_test = Y_test.astype('int')

# Train model
model = LogisticRegression()
model.fit(X_train_features, Y_train)

print("✅ Model trained successfully")

# =========================
# Flask App
# =========================
app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        user_input = request.form["message"]

        if user_input.strip() != "":
            input_data = [user_input]
            input_features = vectorizer.transform(input_data)
            prediction = model.predict(input_features)

            if prediction[0] == 1:
                result = "Ham Mail ✅"
            else:
                result = "Spam Mail ❌"

    return render_template("index.html", result=result)


# =========================
# Run App
# =========================
if __name__ == "__main__":
    app.run(debug=True)