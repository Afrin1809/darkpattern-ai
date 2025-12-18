SEVERITY_MAP = {
    "hidden_cost": "High",
    "forced_action": "High",
    "confirmshaming": "Medium",
    "urgency": "Low"
}

def get_severity(label):
    return SEVERITY_MAP.get(label, "Low")
