# model/train_model.py

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

# Dataset:
# [age, academic_score, code_interest, design_interest, data_interest, communication, problem_solving, career]

data = [
    [21, 75, 5, 2, 4, 3, 4, "Software Developer"],
    [22, 82, 4, 1, 5, 3, 5, "Data Analyst"],
    [20, 70, 2, 5, 1, 4, 3, "UI/UX Designer"],
    [23, 78, 4, 3, 3, 4, 4, "Web Developer"],
    [21, 65, 3, 2, 2, 5, 3, "Tester"],
    [24, 88, 5, 1, 4, 3, 5, "Software Developer"],
    [22, 72, 1, 5, 1, 4, 2, "UI/UX Designer"],
    [23, 80, 3, 2, 5, 2, 5, "Data Analyst"],
    [25, 85, 4, 2, 4, 4, 4, "Cloud Engineer"],
    [24, 79, 5, 2, 3, 3, 4, "Web Developer"],
    [23, 68, 3, 1, 2, 4, 3, "Tester"],
    [22, 90, 4, 2, 5, 4, 5, "Cloud Engineer"],
]

X = [row[:7] for row in data]   # inputs
y = [row[7] for row in data]    # output (career)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

model = RandomForestClassifier()
model.fit(X_train, y_train)

current_dir = os.path.dirname(os.path.abspath(__file__))
model_file = os.path.join(current_dir, "career_model.pkl")
joblib.dump(model, model_file)

print("✅ Model trained and saved as:", model_file)
