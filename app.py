import os
import pandas as pd
from flask import Flask, render_template, request, jsonify
from model import predict_cash

app = Flask(__name__)

# Absolute path so it works on any server
BASE = os.path.dirname(os.path.abspath(__file__))
data = pd.read_csv(os.path.join(BASE, "atm_cash_demand_dataset.csv"))
data['date'] = pd.to_datetime(data['date'])
data['day'] = data['date'].dt.day

# Loading page
@app.route("/")
def loading():
    return render_template("loading.html")

# Main prediction page
@app.route("/home", methods=["GET", "POST"])
def index():
    prediction = None
    if request.method == "POST":
        withdrawals = int(request.form["withdrawals"])
        day = int(request.form["day"])
        month = int(request.form["month"])
        weekday = int(request.form["weekday"])
        prediction = predict_cash(withdrawals, day, month, weekday)
    return render_template("index.html", prediction=prediction)

# API: history for a given day-of-month
@app.route("/api/day-history")
def day_history():
    day = request.args.get("day", type=int)
    if day is None:
        return jsonify({"error": "day param required"}), 400
    filtered = data[data['day'] == day].sort_values('date')
    result = [
        {
            "date": row['date'].strftime("%Y-%m-%d"),
            "withdrawals": int(row['withdrawals']),
            "amount": int(row['amount'])
        }
        for _, row in filtered.iterrows()
    ]
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
