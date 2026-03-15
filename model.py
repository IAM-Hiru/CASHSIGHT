import os
import pandas as pd
from sklearn.linear_model import LinearRegression

# Absolute path so it works on any server
BASE = os.path.dirname(os.path.abspath(__file__))
data = pd.read_csv(os.path.join(BASE, "atm_cash_demand_dataset.csv"))

# Convert date column
data['date'] = pd.to_datetime(data['date'])

# Create new features
data['day'] = data['date'].dt.day
data['month'] = data['date'].dt.month
data['weekday'] = data['date'].dt.weekday

# Input features
X = data[['withdrawals', 'day', 'month', 'weekday']]

# Target
y = data['amount']

# Train model
model = LinearRegression()
model.fit(X, y)

def predict_cash(withdrawals, day, month, weekday):
    prediction = model.predict([[withdrawals, day, month, weekday]])
    return round(prediction[0], 2)
