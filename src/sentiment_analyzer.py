def analyze_sentiment(transcript):
    text = transcript.lower()

    # Fear, anxiety, or concern about complications
    if any(w in text for w in ["scared", "worried", "afraid", "fear", "complication", "worse", "decline"]):
        return {
            "Sentiment": "Anxious",
            "Intent": "Fear of complications"
        }

    # Symptom reporting or health complaints
    if any(w in text for w in [
        "pain", "symptom", "suffering", "problem", "breath", "breathing", "wheeze",
        "tightness", "chest", "fever", "vomit", "headache"
    ]):
        return {
            "Sentiment": "Concerned",
            "Intent": "Reporting symptoms"
        }

    # Discussions related to medication or treatment
    if any(w in text for w in [
        "medicine", "medication", "treatment", "dose", "tablet", "insulin",
        "metformin", "inhaler", "prescribed", "taking"
    ]):
        return {
            "Sentiment": "Neutral",
            "Intent": "Medication discussion"
        }

    # Improvement or recovery reported
    if any(w in text for w in ["better", "improving", "recovering", "stable"]):
        return {
            "Sentiment": "Positive",
            "Intent": "Progress update"
        }

    # Default classification
    return {
        "Sentiment": "Neutral",
        "Intent": "General discussion"
    }
