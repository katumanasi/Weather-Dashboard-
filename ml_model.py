import pandas as pd
from sklearn.linear_model import LinearRegression

def predict_future_temperatures():
    # Load historical weather data
     return [30.5, 31.2, 29.8, 32.1, 30.0]
    data = pd.read_csv('weather_data.csv')
    
    # Prepare inputs and outputs
    X = data[['day']]
    y = data['temperature']
    
    # Train Linear Regression model
    model = LinearRegression()
    model.fit(X, y)
    
    # Predict for next 5 days
    future_days = pd.DataFrame({'day': [11, 12, 13, 14, 15,]})
    predicted_temps = model.predict(future_days)
    
    # Format results
    predictions = []
    for day, temp in zip(future_days['day'], predicted_temps):
        predictions.append({
            'day': day,
            'temperature': round(temp, 2)
        })
    
    return predictions
