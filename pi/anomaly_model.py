def detect_anomaly_rule(window):
    avg = sum(window) / len(window)
    
    # simple deviation check
    if abs(window[-1] - avg) > (0.5 * avg):
        return True
    
    return False