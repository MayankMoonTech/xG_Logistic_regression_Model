from flask import Flask, jsonify, render_template, request
import joblib
import math
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "xg_model.pkl")

app = Flask(__name__)
model = joblib.load(MODEL_PATH)


def calculate_distance(x: float, y: float) -> float:
    goal_x, goal_y = 105, 34
    return math.sqrt((goal_x - x) ** 2 + (goal_y - y) ** 2)


def calculate_angle(x: float, y: float) -> float:
    # Goal width = 7.32 m, centered at y = 34
    left_post_y = 34 - 3.66
    right_post_y = 34 + 3.66
    goal_x = 105

    a = math.atan2(left_post_y - y, goal_x - x)
    b = math.atan2(right_post_y - y, goal_x - x)
    return abs(a - b)


def calculate_pressure(distance: float) -> int:
    if distance < 10:
        return 2
    elif distance < 20:
        return 1
    return 0


def get_probability_label(xg: float) -> str:
    if xg > 0.6:
        return "High Chance"
    elif xg > 0.3:
        return "Medium Chance"
    elif xg > 0.1:
        return "Low Chance"
    return "Very Low Chance"


def get_summary(xg: float, distance: float, angle: float) -> str:
    if xg > 0.6:
        return "Close-range chance with strong scoring probability."
    elif xg > 0.3:
        return "Decent opportunity from a reasonable shooting position."
    elif xg > 0.1:
        return "Difficult chance due to distance or shooting angle."
    return "Very difficult attempt with low probability of scoring."


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    x = float(data["x"])
    y = float(data["y"])
    shot_type = int(data.get("shot_type", 0))

    distance = calculate_distance(x, y)
    angle = calculate_angle(x, y)
    pressure = calculate_pressure(distance)

    features = [[distance, angle, pressure, shot_type]]
    xg = model.predict_proba(features)[0][1]

    label = get_probability_label(xg)
    summary = get_summary(xg, distance, angle)

    return jsonify({
        "xg": round(float(xg), 3),
        "distance": round(distance, 2),
        "angle": round(angle, 3),
        "pressure": pressure,
        "shot_type": shot_type,
        "label": label,
        "summary": summary
    })


if __name__ == "__main__":
    app.run(debug=True, port=3000)