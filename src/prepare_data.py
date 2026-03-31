import json
import math
import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EVENTS_PATH = os.path.join(BASE_DIR, "data", "open-data", "data", "events")
OUTPUT_PATH = os.path.join(BASE_DIR, "data", "shots_5000.csv")

MAX_SAMPLES = 5000
shots_data = []


def calculate_distance(x: float, y: float) -> float:
    goal_x, goal_y = 120, 40
    return math.sqrt((goal_x - x) ** 2 + (goal_y - y) ** 2)


def calculate_angle(x: float, y: float) -> float:
    goal_width = 7.32
    goal_x = 120
    left_post_y = 40 - goal_width / 2
    right_post_y = 40 + goal_width / 2

    a = math.sqrt((goal_x - x) ** 2 + (left_post_y - y) ** 2)
    b = math.sqrt((goal_x - x) ** 2 + (right_post_y - y) ** 2)
    c = goal_width

    if a == 0 or b == 0:
        return 0.0

    value = (a * a + b * b - c * c) / (2 * a * b)
    value = max(-1.0, min(1.0, value))
    return math.acos(value)


def calculate_pressure(distance: float) -> int:
    # Engineered proxy variable since raw CSV doesn't contain pressure
    if distance < 10:
        return 2   # High
    elif distance < 20:
        return 1   # Medium
    return 0       # Low


if not os.path.exists(EVENTS_PATH):
    raise FileNotFoundError(f"Events folder not found: {EVENTS_PATH}")


for file_name in os.listdir(EVENTS_PATH):
    if not file_name.endswith(".json"):
        continue

    if len(shots_data) >= MAX_SAMPLES:
        break

    file_path = os.path.join(EVENTS_PATH, file_name)

    try:
        with open(file_path, encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print(f"Skipping {file_name}: {e}")
        continue

    for event in data:
        if len(shots_data) >= MAX_SAMPLES:
            break

        if event.get("type", {}).get("name") != "Shot":
            continue

        loc = event.get("location", [None, None])
        if loc[0] is None or loc[1] is None:
            continue

        x, y = loc
        distance = calculate_distance(x, y)
        angle = calculate_angle(x, y)
        pressure = calculate_pressure(distance)

        outcome = event.get("shot", {}).get("outcome", {}).get("name")
        goal = 1 if outcome == "Goal" else 0

        body_part = event.get("shot", {}).get("body_part", {}).get("name")
        shot_type = 1 if body_part == "Head" else 0

        shots_data.append({
            "distance": distance,
            "angle": angle,
            "pressure": pressure,
            "shot_type": shot_type,
            "goal": goal
        })

df = pd.DataFrame(shots_data)
df.to_csv(OUTPUT_PATH, index=False)

print("Dataset created successfully")
print("Shape:", df.shape)
print("Saved at:", OUTPUT_PATH)