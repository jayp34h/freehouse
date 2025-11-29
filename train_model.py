import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import pickle

# 1) Data load
df = pd.read_csv("Housing.csv")

# 2) Target / features split
y = df["price"]
X = df.drop("price", axis=1)

# 3) Yes/No ko 0/1 me convert
yes_no_cols = [
    "mainroad",
    "guestroom",
    "basement",
    "hotwaterheating",
    "airconditioning",
    "prefarea"
]

for col in yes_no_cols:
    X[col] = X[col].map({"yes": 1, "no": 0})

# 4) Furnishingstatus ko one-hot
X = pd.get_dummies(X, columns=["furnishingstatus"], drop_first=False)

# 5) RandomForest train
model = RandomForestRegressor(
    n_estimators=200,
    random_state=42,
    n_jobs=-1
)
model.fit(X, y)

# 6) Save model + columns
with open("random_forest_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("model_columns.pkl", "wb") as f:
    pickle.dump(list(X.columns), f)

print("Model & columns saved successfully!")
