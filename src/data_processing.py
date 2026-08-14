import pandas as pd
from sklearn.model_selection import train_test_split

def load_and_prepare_data(path="data/raw/calories.csv"):
    df = pd.read_csv(path)
    df["Gender"] = df["Gender"].map({"male": 0, "female": 1})
    df = df.drop(columns=["User_ID"])
    # Body_Temp outliers (369, from EDA) are kept — likely real physiological
    # variation from workout intensity, not data errors, and Body_Temp is a
    # strong predictor (corr 0.825) so removing them risks losing real signal.
    return df

def get_features_and_target(df):
    X = df.drop(columns=["Calories"])
    y = df["Calories"]
    return X, y

def split_data(X, y, test_size=0.2, random_state=42):
    return train_test_split(X, y, test_size=test_size, random_state=random_state)

if __name__ == "__main__":
    df = load_and_prepare_data()
    X , y = get_features_and_target(df)
    X_train, X_test, y_train, y_test = split_data(X, y)
    print("Train shape:", X_train.shape)
    print("Test shape:", X_test.shape)

# if __name__ == "__main__":
#     df = load_and_prepare_data()
#     X , y = get_features_and_target(df)
#     print("X shape:", X.shape)
#     print("y shape:", y.shape)
#     print(X.columns.tolist())

# if __name__ == "__main__":
#     df = load_and_prepare_data()
#     print(df.columns.tolist())
#     print(df.shape)

# if __name__ == "__main__":
#     df = load_and_prepare_data()
#     print(df["Gender"].head())
#     print(df["Gender"].unique())