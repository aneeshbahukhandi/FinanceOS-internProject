# 💰 FinanceOS

FinanceOS is a Financial Analytics Dashboard built using FastAPI and Streamlit. The platform provides real-time insights into cash flow, customer risk analysis, and actionable business recommendations through an interactive dashboard.

---

## 📌 Project Overview

FinanceOS helps businesses monitor their financial health by:

- Tracking current cash position
- Forecasting future cash inflows
- Identifying high-risk customers
- Generating recommendation-based actions
- Visualizing financial analytics through dashboards

This project demonstrates backend API development, analytics processing, and frontend dashboard visualization.

---

## 🚀 Features

### 💵 Cash Flow Analytics
- Current cash balance monitoring
- 30-day cash inflow forecasting
- Forecast trend visualization

### ⚠️ Risk Analysis
- Customer risk scoring engine
- Risk distribution analytics
- Identification of high-risk customers

### 📈 Recommendation Engine
- Automated action recommendations
- Payment reminder suggestions
- Collection call recommendations
- Customer monitoring insights

### 📊 Interactive Dashboard
- KPI cards
- Charts and graphs
- Data tables
- Real-time API integration

---

## 🛠 Technology Stack

### Backend
- FastAPI
- Python

### Frontend
- Streamlit

### Data Processing
- Pandas
- NumPy

### Visualization
- Plotly

### Data Storage
- CSV-based datasets

---

## 📂 Project Structure

```text
FinanceOS/
│
├── app/
│   ├── data/
│   │   ├── generated/
│   │   │   ├── customers.csv
│   │   │   ├── invoices.csv
│   │   │   ├── payment_behavior.csv
│   │   │   ├── transactions.csv
│   │   │   └── vendors.csv
│   │   │
│   │   └── seed/
│   │       ├── behavior.py
│   │       ├── config.py
│   │       ├── entities.py
│   │       ├── generator.py
│   │       ├── invoices.py
│   │       ├── test_entities.py
│   │       └── transaction.py
│   │
│   ├── engines/
│   │   └── risk_engine.py
│   │
│   ├── services/
│   │   ├── cashflow.py
│   │   ├── forecast_service.py
│   │   ├── recommendation_service.py
│   │   └── risk_service.py
│   │
│   └── main.py
│
├── frontend/
│   └── dashboard.py
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone <repository-url>
cd FinanceOS
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### macOS/Linux

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

### Start FastAPI Backend

From project root:

```bash
uvicorn app.main:app --reload
```

Backend will run at:

```text
http://127.0.0.1:8000
```

### API Documentation

```text
http://127.0.0.1:8000/docs
```

---

### Start Streamlit Dashboard

Open another terminal:

```bash
streamlit run frontend/dashboard.py
```

Dashboard will open at:

```text
http://localhost:8501
```

---

## 🔌 API Endpoints

### Home

```http
GET /
```

Returns application status.

---

### Cash Position

```http
GET /cashflow/position
```

Returns current cash balance.

---

### Risk Scores

```http
GET /predictions/risk
```

Returns customer risk scores.

---

### Cash Flow Forecast

```http
GET /predictions/cashflow
```

Returns predicted cash inflow for the next 30 days.

---

### Recommendations

```http
GET /recommendations/actions
```

Returns recommended actions based on customer risk.

---

## 📊 Dashboard Modules

### KPI Section
- Cash Balance
- High Risk Customers
- 30-Day Forecast

### Cash Flow Tab
- Current cash position
- Forecast visualization

### Risk Analysis Tab
- Risk distribution histogram
- Top 10 risky customers
- Risk comparison charts

### Recommendations Tab
- Recommendation summary
- Action distribution chart
- Detailed recommendations table

---

## 🧠 Business Logic

### Risk Score Formula

Risk scores are calculated using:

- Payment delay history
- Outstanding invoice amount
- Customer payment behavior

Higher scores indicate increased financial risk.

---

### Recommendation Rules

| Risk Score | Recommendation |
|------------|---------------|
| < 30 | Normal Monitoring |
| 30 - 35 | Send Payment Reminder |
| > 35 | Immediate Collection Call |

---

## 🎯 Learning Outcomes

This project demonstrates:

- Backend API Development using FastAPI
- Data Processing using Pandas
- Financial Analytics
- Dashboard Development using Streamlit
- Data Visualization using Plotly
- Modular Software Architecture

---

## 📸 Sample Dashboard

FinanceOS Dashboard includes:

- Cash Flow Forecasting
- Customer Risk Analytics
- Recommendation Engine
- Interactive Visualizations

---

## 👨‍💻 Author

**Aneesh Bahukhandi**

FinanceOS Internship Project

Built using FastAPI, Streamlit, Pandas, and Plotly.

---

## 📄 License

This project was developed for educational and internship purposes.