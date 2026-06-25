from fastapi import FastAPI
from app.services.cashflow import get_cash_position
from app.services.risk_service import get_risk_scores
from app.services.recommendation_service import get_recommendations
from app.services.forecast_service import get_cashflow_forecast

app = FastAPI()

@app.get("/")
def home():
    return {"message": "FinanceOS"}

@app.get("/cashflow/position")
def cash_position():
    return get_cash_position()

@app.get("/predictions/risk")
def risk_scores():
    return get_risk_scores()

@app.get("/test")
def test():
    return {"hello": "world"}

@app.get("/recommendations/actions")
def recommendations():
    return get_recommendations()

@app.get("/predictions/cashflow")
def cashflow_forecast():
    return get_cashflow_forecast()