from fastapi import FastAPI
import joblib
import pandas as pd
from src.met_calculator import calculate_calories
import mysql.connector

app = FastAPI()

model = joblib.load("models/calories_model.pkl")

@app.get("/")
def read_root():
    return {"message": "Calories Burnt Prediction API is running"}

@app.post("/predict/cardio")
def predict_cardio(gender: int, age: int, height: float, weight: float,
                    duration: float, heart_rate: float, body_temp: float):
    X = pd.DataFrame([[gender, age, height, weight, duration, heart_rate, body_temp]],
                      columns=["Gender", "Age", "Height", "Weight", "Duration", "Heart_Rate", "Body_Temp"])
    prediction = model.predict(X)[0]
    return {"predicted_calories": round(float(prediction), 2)}

@app.post("/predict/gym")
def predict_gym(activity: str, weight_kg: float, duration_minutes: float):
    calories = calculate_calories(activity, weight_kg, duration_minutes)
    return {"activity": activity, "predicted_calories": calories}

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Hansraj@30",
        database="calories_app"
    )

@app.post("/logs")
def create_log(user_id: int, log_date: str, activity_type: str,
                exercise_name: str, duration_minutes: float, calories_burnt: float):
    conn = get_db_connection()
    cursor = conn.cursor()
    query = """
        INSERT INTO logs (user_id, log_date, activity_type, exercise_name, duration_minutes, calories_burnt)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.execute(query, (user_id, log_date, activity_type, exercise_name, duration_minutes, calories_burnt))
    conn.commit()
    cursor.close()
    conn.close()
    return {"message": "Log saved successfully"} 

@app.get("/logs/summary")
def get_summary(user_id: int, period: str = "week"):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if period == "week":
        query = """
            SELECT YEARWEEK(log_date) AS period, SUM(calories_burnt) AS total_calories
            FROM logs WHERE user_id = %s GROUP BY YEARWEEK(log_date)
        """
    elif period == "month":
        query = """
            SELECT DATE_FORMAT(log_date, '%%Y-%%m') AS period, SUM(calories_burnt) AS total_calories
            FROM logs WHERE user_id = %s GROUP BY DATE_FORMAT(log_date, '%%Y-%%m')
        """
    elif period == "year":
        query = """
            SELECT YEAR(log_date) AS period, SUM(calories_burnt) AS total_calories
            FROM logs WHERE user_id = %s GROUP BY YEAR(log_date)
        """
    else:
        return {"error": "period must be 'week', 'month', or 'year'"}

    cursor.execute(query, (user_id,))
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return {"period_type": period, "data": results}