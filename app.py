from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "8792460b9973ac4c5152b57c12fd072f"  #openweathermap.org
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    if request.method == "POST":
        city = request.form.get("city")
        response = requests.get(BASE_URL, params={
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        })
        data = response.json()
        if data.get("cod") == 200:
            weather = {
                "city": city,
                "temp": data["main"]["temp"],
                "description": data["weather"][0]["description"]
            }
        else:
            weather = {"error": "City not found"}
    return render_template("index.html", weather=weather)

if __name__ == "__main__":
    app.run(debug=True)
