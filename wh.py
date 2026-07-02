import requests

city = input("Enter city: ")

API_KEY = "e0c6318411a338a1dda4dfe1c4c8069e"

url = (
    f"https://api.openweathermap.org/data/2.5/weather?"
    f"q={city}&appid={API_KEY}&units=metric"
)

response = requests.get(url)

data = response.json()

if response.status_code == 200:
    print("\nWeather Report")
    print("City:", data["name"])
    print("Temperature:", data["main"]["temp"], "°C")
    print("Humidity:", data["main"]["humidity"], "%")
    print("Condition:", data["weather"][0]["main"])

else:
    print("City not found")