from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)

latest_alert = None

@app.route("/")
def home():
    return "Backend running"

@app.route("/send-alert", methods=["POST"])
def send_alert():
    global latest_alert
    data = request.json

    latest_alert = {
        "type": data["type"],
        "location": data["location"],
        "time": datetime.now().strftime("%H:%M:%S")
    }

    return jsonify({"status": "Alert broadcasted"})

@app.route("/get-latest-alert")
def get_latest_alert():
    return jsonify(latest_alert)

if __name__ == "__main__":
    app.run(debug=True)
