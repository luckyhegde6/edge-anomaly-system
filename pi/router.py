from config import ANOMALY_THRESHOLD

def route(anomaly_score):
    if anomaly_score > 0.9:
        return "critical"
    elif anomaly_score > ANOMALY_THRESHOLD:
        return "analysis"
    else:
        return "fast"