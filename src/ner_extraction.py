def extract_medical_data(transcript):
    text = transcript.lower()

    # Symptom mapping for normalization
    SYMPTOM_MAP = {
        "breath": "Breathing difficulty",
        "breathing": "Breathing difficulty",
        "wheeze": "Breathing difficulty",
        "shortness of breath": "Breathing difficulty",
        "headache": "Headache",
        "ache": "Body ache",
        "achy": "Body ache",
        "pain": "Body ache",
        "weak": "Fatigue / Weakness",
        "tired": "Fatigue / Weakness",
        "exhausted": "Fatigue / Weakness",
        "blurred vision": "Blurred vision",
        "fever": "Fever",
        "chest": "Chest discomfort"
    }

    symptoms = []
    for key, mapped in SYMPTOM_MAP.items():
        if key in text:
            symptoms.append(mapped)

    symptoms = list(set(symptoms))  # Remove duplicates

    # Medication extraction
    KEY_MEDICATIONS = ["insulin", "metformin", "paracetamol", "aspirin", "inhaler"]
    medications = [med.title() for med in KEY_MEDICATIONS if med in text]

    # Reported medical conditions
    KEY_CONDITIONS = ["diabetes", "asthma", "hypertension", "arthritis"]
    conditions = [cond.title() for cond in KEY_CONDITIONS if cond in text]

    # Build output report
    report = {
        "Symptoms": symptoms or ["Not clearly stated"],
        "Diagnosis": conditions or ["No formal diagnosis provided"],
        "Treatment": medications or ["Not mentioned"],
        "Prognosis": "Worsening" if any(w in text for w in ["worse", "bad"]) else "Not mentioned"
    }

    return report
