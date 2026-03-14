from flask import Flask, render_template, request
import numpy as np
import joblib

app = Flask(__name__)

# Load saved files
model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")
encoders = joblib.load("encoders.pkl")
target_encoder = joblib.load("target_encoder.pkl")

num_cols = ['Age','Daily_Walk_km','Screen_Time_hrs','Sleep_hrs','Study_Work_hrs']

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None

    if request.method == "POST":

        age = float(request.form["age"])
        gender = request.form["gender"].lower()
        walk = float(request.form["walk"])
        screen = float(request.form["screen"])
        sleep = float(request.form["sleep"])
        study = float(request.form["study"])
        activity = request.form["activity"].lower()
        diet = request.form["diet"].lower()
        caffeine = request.form["caffeine"].lower()

        # Encode categorical
        gender = encoders["Gender"].transform([gender])[0]
        activity = encoders["Activity_Level"].transform([activity])[0]
        diet = encoders["Diet_Quality"].transform([diet])[0]
        caffeine = encoders["Caffeine_Intake"].transform([caffeine])[0]

        # Create feature array (order must match training)
        features = np.array([[age, walk, screen, sleep, study,
                              gender, activity, diet, caffeine]])

        # Scale numeric columns
        features[:, :5] = scaler.transform(features[:, :5])

        pred = model.predict(features)
        prediction = target_encoder.inverse_transform(pred)[0]

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)