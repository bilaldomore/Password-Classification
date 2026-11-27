
from flask import Flask, render_template, request
import pickle

# Connect Flask with our frontend folder
app = Flask(
    __name__,
    template_folder="frontend",
    static_folder="frontend"
)

# Load trained Machine Learning model
with open("password_model.pkl", "rb") as file:
    model = pickle.load(file)


# Extract password features
def extract_features(password):

    length = len(password)

    uppercase = sum(c.isupper() for c in password)

    lowercase = sum(c.islower() for c in password)

    numeric = sum(c.isdigit() for c in password)

    special = sum(not c.isalnum() for c in password)

    return [[length, uppercase, lowercase, numeric, special]]


# Homepage
@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        password = request.form.get("password", "")

        if password:

            features = extract_features(password)

            prediction = model.predict(features)[0]

            labels = {
                0: "Weak",
                1: "Medium",
                2: "Strong"
            }

            result = labels[int(prediction)]

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
