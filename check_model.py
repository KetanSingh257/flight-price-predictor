import joblib

obj = joblib.load("flight_price_model.pkl")

print(type(obj))