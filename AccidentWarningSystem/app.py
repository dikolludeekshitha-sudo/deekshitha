from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/risk", methods=["POST"])
def risk():

    data = request.get_json()

    try:
        speed = float(data.get("speed"))
    except (TypeError, ValueError, AttributeError):
        return jsonify({"error": "Invalid speed"}), 400

    weather = data.get("weather")
    time = data.get("time")

    if speed < 0:
        return jsonify({"error": "Invalid speed"}), 400

    if weather not in ["clear", "rain"] or time not in ["day", "night"]:
        return jsonify({"error": "Invalid selection"}), 400

    if speed > 50 and weather == "rain" and time == "night":
        risk = "VERY HIGH 🔴🔴"
        advice = "Reduce speed immediately!"

    elif weather == "rain" and time == "night":
        risk = "HIGH 🔴"
        advice = "Drive carefully!"

    else:
        risk = "MEDIUM 🟡"
        advice = "Stay alert and follow traffic rules."

    return jsonify({
        "risk": risk,
        "advice": advice
    })


if __name__ == "__main__":
    app.run(debug=True)