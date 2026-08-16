# Calories Burnt Prediction App

A full-stack machine learning application that predicts calories burnt during cardio workouts using a trained regression model, and calculates calories for gym/strength workouts using exercise-science-based formulas — with all workouts logged to a database and summarized by week, month, and year.

Built as a first data science project, end-to-end: from raw data and EDA through a trained model, a database, a working API, and a functioning UI.

## Problem Statement

Most calorie-tracking apps either require expensive wearables or give generic, unpersonalized estimates. This project explores two complementary approaches to estimating calorie burn:

1. **Cardio workouts** — predicted using a machine learning model trained on real physiological data (heart rate, duration, body temperature, etc.).
2. **Strength/gym workouts** — calculated using MET (Metabolic Equivalent of Task) values from established exercise science, since no dataset maps specific lifts to calorie burn.

The goal was to build this the way a real product would be built — with a tested data pipeline, a documented model comparison, a real database, and a working interface — rather than stopping at a notebook.

## Features (Current)

- **Cardio calorie prediction** — XGBoost regression model trained on a 15,000-row benchmark dataset (age, gender, height, weight, duration, heart rate, body temperature → calories).
- **Gym/strength calorie calculator** — MET-based formula calculator, grouped by exercise category and effort level (see "Design Decisions" below for why).
- **Persistent logging** — every prediction can be saved to a MySQL database, tied to a user.
- **Weekly / monthly / yearly summaries** — aggregate calorie totals, viewable as a chart and table.
- **Full working pipeline** — Streamlit frontend → FastAPI backend → trained model + MET calculator → MySQL database, all connected and tested end-to-end.

## Tech Stack

- **Data & Modeling:** Python, pandas, NumPy, scikit-learn, XGBoost, Matplotlib/Seaborn
- **Backend:** FastAPI, Uvicorn
- **Database:** MySQL
- **Frontend:** Streamlit
- **Tooling:** Git/GitHub, Jupyter Notebooks, VS Code

## Dataset & EDA Summary

Dataset: [Calories Burnt Prediction](https://www.kaggle.com/datasets/ruchikakumbhar/calories-burnt-prediction) (Kaggle, CC0 license) — 15,000 rows, 9 columns, no missing values, 0 duplicates.

**Key findings from EDA** (full analysis in `notebooks/01_eda.ipynb`):
- **Strongest predictors of Calories:** Duration (corr. 0.955), Heart_Rate (corr. 0.898), Body_Temp (corr. 0.825).
- **Weakest predictors:** Age (0.154), Weight (0.035), Height (0.018).
- Duration, Heart_Rate, and Body_Temp are correlated with each other too — a multicollinearity pattern that turned out to meaningfully affect model choice (see below).
- Calories is moderately right-skewed (skew 0.505); Body_Temp is left-skewed (skew -0.994) with 369 outliers, kept in the data since they reflect genuine physiological variation from workout intensity, not data errors.
- Gender showed only a ~2-calorie difference in median calorie burn — not a meaningful independent effect in this dataset.

## Model Comparison

Three regression models were trained and compared on an 80/20 train/test split:

| Model | MAE | RMSE | R² |
|---|---|---|---|
| Linear Regression | 8.44 | 11.49 | 0.9673 |
| Random Forest | 1.72 | 2.67 | 0.9982 |
| **XGBoost (selected)** | **1.50** | **2.14** | **0.9989** |

**A finding worth noting:** Linear Regression's coefficients did *not* rank Duration/Heart_Rate as most influential, despite them having the highest correlation with Calories — Body_Temp had the largest coefficient magnitude instead. This is a direct consequence of multicollinearity (Duration, Heart_Rate, and Body_Temp are correlated with each other), which makes Linear Regression's individual coefficients unreliable for judging feature importance. Tree-based models (Random Forest, XGBoost) aren't affected the same way, which is part of why they performed better here.

**On accuracy:** XGBoost's R² of 0.9989 is consistent with published results on this exact benchmark dataset (multiple independent projects report R² in the 0.95–1.00 range here). This reflects genuinely strong performance *on this clean, structured dataset* — it is not a claim that real-world wearable-based calorie tracking achieves this accuracy. Real-world calorie estimation (from any method, including commercial wearables) carries meaningfully higher error, since sensor noise and unreliable self-reported data (like body weight) aren't present in a clean benchmark dataset.

## Design Decisions Worth Knowing

- **MET values are grouped by category/effort level, not by individual exercise name.** The Compendium of Physical Activities (the standard reference for MET values) does not assign a distinct value to, say, "barbell curl" vs. "hammer curl" — it only categorizes by effort level (light/moderate/vigorous) and activity type. Assigning artificially precise per-exercise values would misrepresent the science, so this app uses honest category-level estimates for strength training, while cardio machines (which the Compendium does document individually by pace/intensity) get their own specific values.
- **User_ID was dropped as a feature** — confirmed via EDA to have no real relationship with Calories.
- **Body_Temp's 369 statistical outliers were kept, not removed** — they're a strong predictor (corr. 0.825) and most plausibly reflect real workout intensity rather than data errors.

## Architecture

```
Streamlit Frontend  →  FastAPI Backend  →  XGBoost Model (cardio)
   (forms, charts)        (REST API)    →  MET Calculator (gym)
                                          →  MySQL Database (logs, users)
```

## How to Run Locally

```bash
# Clone and set up environment
git clone https://github.com/hans-raj-sharma/calories-burnt-app.git
cd calories-burnt-app
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Set up the database
mysql -u root -p < sql/schema.sql

# Terminal 1 — start the backend
uvicorn api.main:app --reload

# Terminal 2 — start the frontend
streamlit run frontend/app.py
```

## Known Limitations

- **No user authentication.** Users are identified by a manually entered numeric ID rather than a real login system — this is the most significant current limitation and the top priority for future work.
- **Not deployed.** Currently runs locally only; deployment was intentionally deferred until authentication is in place, since deploying an app with an open, un-authenticated user ID field would expose all users' data to each other.
- **Gym calorie estimates are formula-based, not personalized** — they reflect population-average MET values, not an individual's actual physiological response (unlike sensor-based wearable tracking).

## Project Structure

```
calories-burnt-app/
├── data/raw/              # Dataset (not tracked in Git)
├── notebooks/              # EDA notebook
├── src/                     # Data processing, model training, MET calculator
├── models/                 # Saved trained model (not tracked in Git)
├── api/                      # FastAPI backend
├── frontend/               # Streamlit app
├── sql/                     # Database schema
└── requirements.txt
```
