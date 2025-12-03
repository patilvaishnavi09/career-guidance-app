# 🎓 AI-Based Career Guidance System

An AI-powered full-stack web application that helps students choose the most suitable IT career based on their **academic score, interests, and skills**.

This project uses **Machine Learning + Flask + SQLite + HTML/CSS** to create a complete end-to-end system.

---

## 🚀 Features

- Student inputs:
  - Name & Age  
  - Academic Score (%)  
  - Interest in Coding (1–5)  
  - Interest in Design/UI (1–5)  
  - Interest in Data/Math (1–5)  
  - Communication skills (1–5)  
  - Problem-solving skills (1–5)

- AI model predicts the best IT career option:
  - Software Developer  
  - Web Developer  
  - Data Analyst  
  - UI/UX Designer  
  - Cloud Engineer  
  - Tester  

- Attractive UI with modern card-based design  
- Stores student data + prediction in SQLite database  
- ML model saved using joblib  

---

## 🧠 Machine Learning Used

- **Algorithm:** Random Forest Classifier  
- **Input Features:**  
  - Age  
  - Academic Score  
  - Coding Interest  
  - Design Interest  
  - Data/Math Interest  
  - Communication Skills  
  - Problem Solving Skills  
- **Output:** Recommended Career  
- Model stored in: `model/career_model.pkl`

---

## 🏗 Project Structure

```text
career_guidance_app/
│
├── app.py                 # Flask backend
├── db.sqlite3             # SQLite database
│
├── model/
│   ├── train_model.py     # ML model training script
│   └── career_model.pkl   # Saved ML model
│
├── templates/
│   ├── index.html         # Input form page
│   └── result.html        # Career result page
│
└── static/
    └── style.css          # UI styling
