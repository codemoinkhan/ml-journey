import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

data = {
    "size":  [500, 750, 1000, 1250, 1500, 1750, 2000, 2250, 2500, 3000],
    "price": [150000, 200000, 250000, 300000, 350000,
              400000, 450000, 500000, 550000, 650000]
}

df = pd.DataFrame(data)

X = df[["size"]]
y = df["price"]

X_train, X_test, y_train, y_test = train_test_split( X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)
print("Model Trained.")

predictions = model.predict(X_test)

print(f"{'Actual prices:':<10} {list(y_test)}")
print(f"{'Predicted prices:':<10} {list(predictions.round())}")

mae = mean_absolute_error(y_test, predictions)
print(f"Mean absolute error: {mae:,.0f}")
print("On average, predictions are of by this amount")

print(f"\nSlope:    {model.coef_[0]:,.0f}")
print(f"Intercept:  {model.intercept_:,.0f}")




