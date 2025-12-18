EXPLANATIONS = {
    "urgency": "Creates artificial pressure to rush decisions",
    "confirmshaming": "Emotionally manipulates user with guilt",
    "forced_action": "Removes user choice to proceed freely",
    "hidden_cost": "Hides true cost until late in process"
}

def explain(label):
    return EXPLANATIONS.get(label, "Potential manipulation detected")
