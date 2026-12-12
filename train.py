import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model  import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
# Data preprocessing
df=pd.read_csv("C:\\ML\\SolarYield\\data\\solar_yield_training_data.csv",sep=',')
print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())
print(df.shape)
print(df.duplicated().sum())
print(df.dtypes)

# Feature and target separation

X = df.drop("daily_energy_kwh", axis=1)

y = df["daily_energy_kwh"]
#

X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)
model=LinearRegression()
model.fit(X_train,y_train)


# prediction 

pred=model.predict(X_test)

# model evaluation
mae=mean_absolute_error(y_test,pred)
mse=mean_squared_error(y_test,pred)
r2=r2_score(y_test,pred)
rmse=np.sqrt(mse)
print("Mean Absolute Error:",mae)
print("Mean Squared Error:",mse)
print("R2 Score:",r2)
print("Root Mean Squared Error:",rmse)


# Graph implementation 

plt.figure(figsize=(8, 5))

plt.scatter(y_test, y_test, color='red', label='Actual Values')
plt.scatter(y_test, pred, color='blue', label='Predicted Values')

plt.xlabel("Actual Energy (kWh)")
plt.ylabel("Energy (kWh)")
plt.title("Actual vs Predicted Solar Energy")

plt.legend()
plt.show()


# intercepts and coefficients

print("INTERCEPT:",model.intercept_)
for feature,coefficients in zip(X.columns,model.coef_):
    print(f"{feature}:{coefficients}")


# residuals
residuals=y_test - pred 
plt.figure(figsize=(8,5))
plt.scatter(pred, residuals, color="purple")

plt.axhline(y=0, color='red', linestyle='--')

plt.xlabel("Predicted Values")
plt.ylabel("Residuals")
plt.title("Residual Plot")

plt.show()

import joblib

joblib.dump(model, r"C:\ML\SolarYield\models\solar_model.pkl")

print("Model saved successfully!")