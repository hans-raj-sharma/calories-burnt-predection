from src.data_processing import load_and_prepare_data, get_features_and_target, split_data
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
import numpy as np
from sklearn.metrics import mean_squared_error

df = load_and_prepare_data()
X, y = get_features_and_target(df)
X_train, X_test, y_train, y_test = split_data(X, y)

print("Data Loaded:", X_train.shape, X_test.shape)

# model = LinearRegression()
# model.fit(X_train, y_train)

# print("Model Trained.")
# print("Coefficients:", model.coef_)

# from sklearn.metrics import mean_absolute_error, r2_score
# import numpy as np
# from sklearn.metrics import mean_squared_error

# preds = model.predict(X_test)

# mae = mean_absolute_error(y_test, preds)
# rmse = np.sqrt(mean_squared_error(y_test, preds))
# r2 = r2_score(y_test, preds)

# print(f"MAE: {mae: .2f}")
# print(f"RMSE: {rmse: .2f}")
# print(f"R2: {r2: .4f}")

from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor

models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(random_state=42),
    "XGBoost": XGBRegressor(random_state=42)
}
results = []

for name, model in models.items():
    model.fit(X_train, y_train)
    preds = model.predict(X_test)

    mae = mean_absolute_error(y_test, preds)
    rmse = np.sqrt(mean_squared_error(y_test, preds))
    r2 = r2_score(y_test, preds)

    results.append({"Model": name, "MAE": mae, "RMSE": rmse, "R2": r2})
    print(f"{name} - MAE: {mae: .2f}, RMSE: {rmse: .2f}, R2: {r2: .4f}")

    import joblib
    import os

    os.makedirs("models", exist_ok=True)
    best_model = models["XGBoost"]
    joblib.dump(best_model, "models/calories_model.pkl")
    print("Best model saved to models/calories_model.pkl")