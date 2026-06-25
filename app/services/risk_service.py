from app.engines.risk_engine import calculate_risk_scores

def get_risk_scores():
    df = calculate_risk_scores()
    return df.to_dict(orient="records")