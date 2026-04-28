import os

# create folder
folder = "student-marks-predictor"
os.makedirs(folder, exist_ok=True)

# ---------------- DATASET ----------------
data_csv = """hours,marks
1,20
2,25
3,35
4,40
5,50
6,60
7,65
8,75
9,85
10,95
"""

with open(f"{folder}/data.csv", "w") as f:
    f.write(data_csv)

# ---------------- MODEL ----------------
model_py = """import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

df = pd.read_csv("data.csv")

X = df[["hours"]]
y = df["marks"]

model = LinearRegression()
model.fit(X, y)

pickle.dump(model, open("model.pkl", "wb"))

print("Model trained successfully!")
"""

with open(f"{folder}/model.py", "w") as f:
    f.write(model_py)

# ---------------- APP ----------------
app_py = """import streamlit as st
import pickle

model = pickle.load(open("model.pkl", "rb"))

st.title("🎓 Student Marks Predictor")

hours = st.slider("Study Hours", 1, 10)

if st.button("Predict"):
    result = model.predict([[hours]])
    st.success(f"Predicted Marks: {round(result[0],2)}")
"""

with open(f"{folder}/app.py", "w") as f:
    f.write(app_py)

print("✅ Project created successfully!")