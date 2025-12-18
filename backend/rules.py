import re

RULES = {
    "urgency": [
        r"only \d+ left",
        r"limited time",
        r"ends in \d+",
        r"hurry"
    ],
    "confirmshaming": [
        r"i hate",
        r"no thanks",
        r"i don't care"
    ],
    "forced_action": [
        r"subscribe to continue",
        r"login required"
    ],
    "hidden_cost": [
        r"extra fees",
        r"\+ .*fees"
    ]
}

def rule_detect(text):
    text = text.lower()
    matches = []

    for label, patterns in RULES.items():
        for p in patterns:
            if re.search(p, text):
                matches.append(label)

    return list(set(matches))
