def show_weather(w: dict) -> None:
    "Print weather data."
    print(w["city"])
    print(w["temp"])  


weather = {"city": "Harbour", "temp": 31}
show_weather(weather)
