# xG Model — Logistic Regression Approach

# Project Overview
This project builds an **Expected Goals (xG)** model using **Logistic Regression**.

The aim is to predict the probability that a shot will become a goal.  
The output is always between **0 and 1**.

For example:
- **0.10** = low chance of scoring
- **0.50** = medium chance
- **0.85** = high chance

---

**What is xG?**
Expected Goals (xG) is a football analytics metric that measures how likely a shot is to result in a goal.

It helps us understand:
- shot quality
- danger of an attacking chance
- decision making in front of goal

---

# Model Used
This project uses **Logistic Regression**, which is a classification model.

It is useful because:
- it works well for probability prediction
- it gives output between 0 and 1
- it is easy interpret

---

# Formula Used

The logistic regression model first calculates:

z = b0 + b1×distance + b2×angle + b3×pressure + b4×shot_type

Then it converts this into probability using the sigmoid function:

xG = 1 / (1 + e^(-z))

---

# Features Used

### 1. Distance
Distance from the goal.  
Usually, shorter distance means higher chance of scoring.

### 2. Angle
Shooting angle toward the goal.  
A better angle usually increases the chance.

### 3. Pressure
Defensive pressure on the shooter.  
More pressure usually reduces the chance.

### 4. Shot Type
Type of shot taken.  
For example:
- foot shot
- header

Different shot types have different scoring probabilities.

# Example

Suppose the trained model is:

z = -0.8987 - 0.0880×distance + 1.0208×angle + 0.0019×pressure - 1.2870×shot_type

Then:

xG = 1 / (1 + e^(-z))

This gives the probability of scoring for a shot.

---

# Why Logistic Regression?
I used logistic regression because:

- it is simple and effective
- it predicts probabilities directly ( works with real-match data - statsbomb )
- it is better than linear regression for goal/no-goal prediction


**** Future Improvements****

In future, this project can be improved by adding:

- shot location coordinates
- body part used
- goalkeeper position
- number of defenders nearby
- match context
- more training data

**Possible advanced models:**
- Random Forest
- XGBoost
- Neural Networks



 **Technologies Used**

- Python
- Flask
- HTML / CSS / JavaScript
- scikit-learn
- pandas
- numpy
- joblib

Commands to executed: 

- git clone
- python -m venv venv
- venv\Scripts\activate
- pip install -r requirements.txt
- python train_model.py
- python app.py
- http://127.0.0.1:3000
