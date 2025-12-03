from flask import Flask, render_template, request
import joblib
import os
import sqlite3

app = Flask(__name__)

# ---------- LOAD MODEL ----------
current_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(current_dir, "model", "career_model.pkl")
model = joblib.load(model_path)


# ---------- DATABASE ----------
def init_db():
    db_path = os.path.join(current_dir, "db.sqlite3")
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            academic_score REAL,
            code_interest INTEGER,
            design_interest INTEGER,
            data_interest INTEGER,
            communication INTEGER,
            problem_solving INTEGER,
            predicted_career TEXT
        )
    """)
    conn.commit()
    conn.close()


def save_user(name, age, academic_score, code_i, design_i, data_i, comm, prob, career):
    db_path = os.path.join(current_dir, "db.sqlite3")
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute("""
        INSERT INTO users(name, age, academic_score, code_interest, design_interest, data_interest,
                          communication, problem_solving, predicted_career)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (name, age, academic_score, code_i, design_i, data_i, comm, prob, career))
    conn.commit()
    conn.close()


init_db()


# ---------- ROUTES ----------
@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    name = request.form.get("name")
    age = int(request.form.get("age"))
    academic_score = float(request.form.get("academic_score"))
    code_i = int(request.form.get("code_interest"))
    design_i = int(request.form.get("design_interest"))
    data_i = int(request.form.get("data_interest"))
    comm = int(request.form.get("communication"))
    prob = int(request.form.get("problem_solving"))

    features = [[age, academic_score, code_i, design_i, data_i, comm, prob]]
    prediction = model.predict(features)[0]

    save_user(name, age, academic_score, code_i, design_i, data_i, comm, prob, prediction)

    return render_template("result.html", name=name, career=prediction)


if __name__ == "__main__":
    app.run(debug=True)
