POLICY_KEYWORDS = [
    "mitarbeiterhandbuch",
    "zuschuss",
    "brille",
    "pc brille",
    "pc-brille",
    "bildschirmbrille",
    "computerarbeitsplatzbrille",
    "punkt",
    "richtlinie",
    "leistung",
]


def contains_policy_keyword(text: str) -> bool:
    t = text.lower()
    return any(k in t for k in POLICY_KEYWORDS)


def route(utterance: str, intent_probs: dict):
    # intent_probs = {"policy_lookup": prob_value}
    if intent_probs.get("policy_lookup", 0.0) >= 0.3 or contains_policy_keyword(utterance):
        return "knowledge_assistant", {"reason": "keyword_or_intent"}
    return "generalist", {"reason": "default"}