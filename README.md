# 🛡️ AI-Powered Citizen Complaint & Crime Analytics System

A full-stack web application for police administration to manage citizen complaints, analyze crime data, and automate report categorization using Machine Learning.

---

## 🚀 Features

- **AI Complaint Classification** — ML model predicts crime category & priority from complaint text
- **FIR/Complaint Management** — File, view, update, and filter complaints
- **Crime Analytics Dashboard** — Charts for trends, categories, priority, and location heatmaps
- **Automated Report Generation** — Daily, weekly, monthly reports
- **Role-Based Authentication** — Admin, Officer, Viewer roles
- **Real-time Search & Filtering** — Search by name, FIR number, category, status, priority

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| Machine Learning | Scikit-learn, TF-IDF, Random Forest |
| Database | SQLite (via SQLAlchemy ORM) |
| Frontend | HTML5, Bootstrap 5, Chart.js |
| Auth | Flask-Login, Werkzeug |

---

## ⚡ Quick Start

### 1. Clone / Extract the project
```bash
cd crime_analytics
```

### 2. Create a virtual environment
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the application
```bash
python run.py
```

### 5. Open in browser
```
http://localhost:5000
```

---

## 🔑 Demo Login Credentials

| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `admin123` |
| Officer | `officer1` | `officer123` |
| Viewer | `viewer` | `viewer123` |

---

## 📁 Project Structure

```
crime_analytics/
├── run.py                     # App entry point
├── requirements.txt
├── app/
│   ├── __init__.py            # App factory, DB init
│   ├── models/
│   │   ├── user.py            # User model (roles, auth)
│   │   ├── complaint.py       # FIR/Complaint model
│   │   └── report.py          # Report model
│   ├── routes/
│   │   ├── auth.py            # Login, logout, register
│   │   ├── main.py            # Dashboard
│   │   ├── complaints.py      # CRUD + AI predict endpoint
│   │   ├── analytics.py       # Chart data APIs
│   │   └── reports.py         # Report generation
│   ├── ml/
│   │   └── classifier.py      # TF-IDF + Random Forest ML model
│   ├── templates/             # Jinja2 HTML templates
│   └── utils/
│       └── seed.py            # Sample data seeder
```

---

## 🤖 Machine Learning Model

- **Algorithm:** Random Forest Classifier
- **Vectorizer:** TF-IDF (bi-gram, 5000 features)
- **Categories:** Theft, Assault, Fraud, Cybercrime, Domestic Violence, Missing Person, Road Accident, Drug Offense, and more
- **Output:** Category prediction + confidence score + priority level

---

## 📊 Resume Description

> Developed a full-stack AI-based web application for police administration to manage citizen complaints, analyze crime-related data, and automate report categorization. Built the backend using Python with Flask and integrated a TF-IDF + Random Forest machine learning model for complaint classification, priority prediction, and crime analytics. Implemented role-based authentication, REST APIs, and interactive dashboards with real-time charts. Designed modules for FIR/complaint tracking, data visualization (Chart.js), and automated report generation. Used SQLite with SQLAlchemy ORM for database management.

**Technologies:** Python, Flask, Scikit-learn, Pandas, SQLAlchemy, SQLite, HTML/CSS, Bootstrap 5, Chart.js, REST API

---

## 👤 Author

Built as a final year / internship project — AI-Powered Crime Analytics System
