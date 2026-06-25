from app.services.risk_service import get_risk_scores

def get_recommendations():
    risks = get_risk_scores()

    recommendations = []

    for customer in risks:
        score = customer["risk_score"]

        if score >= 35:
            action = "Immediate collection call"
        elif score >= 20:
            action = "Send payment reminder"
        else:
            action = "Normal monitoring"

        recommendations.append({
            "customer_id": customer["customer_id"],
            "risk_score": score,
            "action": action
        })

    return recommendations