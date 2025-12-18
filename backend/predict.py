from backend.rules import rule_detect
from backend.ml_model import ml_predict
from backend.severity import get_severity
from backend.explain import explain

def analyze_text(text):
    rule_hits = rule_detect(text)

    if rule_hits:
        label = rule_hits[0]
        method = "Rule-based"
    else:
        label = ml_predict(text)
        method = "ML-based"

    return {
        "label": label,
        "severity": get_severity(label),
        "explanation": explain(label),
        "method": method
    }
