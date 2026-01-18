def predict_fire_risk(temperature, humidity, wind_speed, rainfall):
    if temperature > 35 and humidity < 30 and wind_speed > 20:
        return "High Fire Risk"
    elif temperature > 25 and humidity < 50:
        return "Moderate Fire Risk"
    else:
        return "Low Fire Risk"


temp = float(input("Enter Temperature (°C): "))
humidity = float(input("Enter Humidity (%): "))
wind = float(input("Enter Wind Speed (km/h): "))
rain = float(input("Enter Rainfall (mm): "))

risk = predict_fire_risk(temp, humidity, wind, rain)
print("Forest Fire Risk Level:", risk)
