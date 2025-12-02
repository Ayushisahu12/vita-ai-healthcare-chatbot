import re

# -------------------------
# UPDATED: Symptom keywords
# -------------------------
SYMPTOM_KEYWORDS = {
    "fever",
    "cough",
    "cold",
    "sore throat",
    "headache",
    "dizziness",
    "vomiting",
    "nausea",
    "fatigue",
    "chest pain",
    "breathlessness",
    "body pain",
    "stomach pain",
    "diarrhea",
    "rash"
}


def extract_symptoms(text):
    text = text.lower()
    found = []

    for sym in SYMPTOM_KEYWORDS:
        if sym in text:
            found.append(sym)

    return found


def assess_symptoms(symptoms):
    """Return severity and recommended action."""

    # Emergency symptoms
    emergency_terms = {"chest pain", "breathlessness", "severe headache", "fainting"}
    if any(sym in emergency_terms for sym in symptoms):
        return {
            "severity": "emergency",
            "message": (
                "⚠️ These symptoms may be serious. Please seek immediate medical help "
                "or visit the nearest hospital."
            )
        }

    # Moderate symptoms that need attention
    moderate = {"vomiting", "diarrhea", "high fever", "persistent cough"}
    if any(sym in moderate for sym in symptoms):
        return {
            "severity": "moderate",
            "message": (
                "These symptoms need attention. Stay hydrated, rest well, and monitor your condition. "
                "If they worsen or continue for many days, please consult a doctor."
            )
        }

    # Mild symptoms
    if symptoms:
        return {
            "severity": "mild",
            "message": (
                "These symptoms might be mild, but keep an eye on them. "
                "Rest, hydrate, and take care. If they get worse, consult a doctor."
            )
        }

    # Unknown
    return {
        "severity": "unknown",
        "message": "I couldn't detect specific symptoms. Can you describe it in more detail?"
    }
