from flask import Flask, render_template, request
import pickle
import pandas as pd

# Load model
with open("models.pkl", "rb") as f:
    model = pickle.load(f)

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":

        Age = int(request.form["Age"])
        Sex = request.form["Sex"]
        ChestPainType = request.form["ChestPainType"]
        RestingBP = int(request.form["RestingBP"])
        Cholesterol = int(request.form["Cholesterol"])
        FastingBS = int(request.form["FastingBS"])
        RestingECG = request.form["RestingECG"]
        MaxHR = int(request.form["MaxHR"])
        ExerciseAngina = request.form["ExerciseAngina"]
        Oldpeak = float(request.form["Oldpeak"])
        ST_Slope = request.form["ST_Slope"]

        # Put values into DataFrame (IMPORTANT!)
        input_df = pd.DataFrame([{
            "Age": Age,
            "Sex": Sex,
            "ChestPainType": ChestPainType,
            "RestingBP": RestingBP,
            "Cholesterol": Cholesterol,
            "FastingBS": FastingBS,
            "RestingECG": RestingECG,
            "MaxHR": MaxHR,
            "ExerciseAngina": ExerciseAngina,
            "Oldpeak": Oldpeak,
            "ST_Slope": ST_Slope,
        }])

        prediction = model.predict(input_df)[0]
        result = "YES (Heart Disease)" if prediction == 1 else "NO (Healthy)"

        return render_template("index.html", result=result)

    return render_template("index.html", result=None)


if __name__ == "__main__":
    app.run(debug=True)
