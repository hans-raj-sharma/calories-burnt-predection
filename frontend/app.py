import streamlit as st
import requests

st.title("Calories Burnt Tracker")
st.write("Logs your workouts and track your progress")

st.header("Log a Gym Workout")

user_id = st.number_input("User ID", min_value=1, value=2, step=1)

activity_labels = {
    "Light weight training (isolation exercises, machines)": "resistance_light",
    "Moderate weight training (dumbbell compound lifts)": "resistance_moderate",
    "Heavy/intense weight training (barbell lifts, powerlifting)": "resistance_vigorous",
    "Circuit training (supersets, minimal rest)": "circuit_training",
    "Light bodyweight exercise (planks, core work)": "calisthenics_light",
    "Intense bodyweight exercise (pull-ups, push-ups, dips)": "calisthenics_vigorous",
}

activity_choice = st.selectbox("Activity", list(activity_labels.keys()))
activity = activity_labels[activity_choice]

weight_kg = st.number_input("Your body weight (kg)", min_value=1.0, value=70.0)
duration_minutes = st.number_input("Duration (minutes)", min_value=1.0, value=30.0)
exercise_name = st.text_input("Exercise name (for your own record)", value="barbell_bench_press")

log_date = st.date_input("Date")

if st.button("Calculate & Log Calories"):
    predict_response = requests.post(
        "http://localhost:8000/predict/gym",
        params={"activity": activity, "weight_kg": weight_kg, "duration_minutes": duration_minutes}
    )
    calories = predict_response.json()["predicted_calories"]

    st.success(f"Estimated calories burnt: {calories}")

    log_response = requests.post(
        "http://localhost:8000/logs",
        params={
            "user_id": user_id,
            "log_date": str(log_date),
            "activity_type": "gym",
            "exercise_name": exercise_name,
            "duration_minutes": duration_minutes,
            "calories_burnt": calories
        }
    )

    if log_response.status_code == 200:
        st.success("Saved to your log!")
    else:
        st.error("Failed to save log")

st.header("Log a Cardio Workout")

user_id_cardio = st.number_input("User ID ", min_value=1, value=2, step=1, key="cardio_user_id")
gender = st.selectbox("Gender", ["Male", "Female"])
age = st.number_input("Age", min_value=1, value=25)
height = st.number_input("Height (cm)", min_value=1.0, value=175.0)
weight = st.number_input("Weight (kg)", min_value=1.0, value=70.0, key="cardio_weight")
duration = st.number_input("Duration (minutes)", min_value=1.0, value=30.0, key="cardio_duration")
heart_rate = st.number_input("Average Heart Rate", min_value=1.0, value=110.0)
body_temp = st.number_input("Body Temperature (°C)", min_value=30.0, value=39.0)
cardio_date = st.date_input("Date ", key="cardio_date")

if st.button("Predict & Log Cardio Calories"):
    gender_num = 0 if gender == "Male" else 1

    predict_response = requests.post(
        "http://localhost:8000/predict/cardio",
        params={
            "gender": gender_num, "age": age, "height": height, "weight": weight,
            "duration": duration, "heart_rate": heart_rate, "body_temp": body_temp
        }
    )
    calories = predict_response.json()["predicted_calories"]
    st.success(f"Predicted calories burnt: {calories}")

    log_response = requests.post(
        "http://localhost:8000/logs",
        params={
            "user_id": user_id_cardio, "log_date": str(cardio_date),
            "activity_type": "cardio", "exercise_name": "cardio_session",
            "duration_minutes": duration, "calories_burnt": calories
        }
    )
    if log_response.status_code == 200:
        st.success("Saved to your log!")

st.header("Your Calorie Summary")

summary_user_id = st.number_input("User ID  ", min_value=1, value=2, step=1, key="summary_user_id")
period = st.selectbox("View by", ["week", "month", "year"])

if st.button("Show Summary"):
    response = requests.get(
        "http://localhost:8000/logs/summary",
        params={"user_id": summary_user_id, "period": period}
    )
    data = response.json()["data"]

    if data:
        import pandas as pd
        df = pd.DataFrame(data)
        st.bar_chart(df.set_index("period")["total_calories"])
        st.dataframe(df)
    else:
        st.info("No data found for this user yet.")        
