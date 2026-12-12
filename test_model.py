import joblib
import numpy as np

model = joblib.load(
    r"C:\ML\SolarYield\models\solar_model.pkl"
)

print("Model loaded successfully!")

new_data = np.array([[
    800,   # irradiance
    30,    # temperature
    60,    # humidity
    3,     # wind speed
    7,     # panel capacity
    8,     # sunshine hours
    15     # cloud cover
]])

prediction = model.predict(new_data)

print("Predicted Daily Energy:", prediction[0], "kWh")