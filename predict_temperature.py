import pandas as pd
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# Step 1: Load data
data = pd.read_csv('weather_data.csv')

# Step 2: Prepare inputs (X) and output (y)
X = data[['day']]         # Independent variable
y = data['temperature']   # Dependent variable

# Step 3: Train the model
model = LinearRegression()
model.fit(X, y)

# Step 4: Predict temperature for future days
future_days = pd.DataFrame({'day': [11, 12, 13, 14, 15]})
predicted_temps = model.predict(future_days)

# Step 5: Show predictions
for day, temp in zip(future_days['day'], predicted_temps):
    print(f"Predicted temperature on Day {day}: {round(temp, 2)} °C")

# Step 6: Optional - Plot
plt.scatter(X, y, color='blue', label='Actual Temperatures')
plt.plot(future_days, predicted_temps, color='red', linestyle='--', label='Predictions')
plt.xlabel('Day')
plt.ylabel('Temperature (°C)')
plt.title('Temperature Prediction using Linear Regression')
plt.legend()
plt.grid(True)
plt.show()
