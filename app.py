from flask import Flask, render_template, request
import pandas as pd
from sklearn.linear_model import LinearRegression
app = Flask(__name__)
df = pd.read_csv("dataset.csv")
df = df.drop(columns=["Unnamed: 0"], errors="ignore")
X = df[["TV", "Radio", "Newspaper"]]
y = df["Sales"]
model = LinearRegression()
model.fit(X, y)
@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    if request.method == "POST":
        tv = float(request.form["tv"])
        radio = float(request.form["radio"])
        newspaper = float(request.form["newspaper"])
        input_data = pd.DataFrame({
            "TV": [tv],
            "Radio": [radio],
            "Newspaper": [newspaper]
        })
        prediction = round(model.predict(input_data)[0], 2)
    return render_template("index.html", prediction=prediction)
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False, port=5001)