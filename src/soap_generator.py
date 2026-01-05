def generate_soap_note(transcript, medical_report):
    text = transcript.lower()

    # Input data from previous extraction stage
    symptoms = medical_report.get("Symptoms", [])
    diagnosis = medical_report.get("Diagnosis", [])
    treatment = medical_report.get("Treatment", [])

    # SUBJECTIVE
    subjective = {
        "Chief_Complaint": ", ".join(set(symptoms)) if symptoms else "Not clearly stated",
        "History_of_Present_Illness": "Patient reports symptoms affecting daily activities.",
        "Associated_Symptoms": symptoms or ["Not specified"],
        "Relevant_Medical_History": ", ".join(diagnosis) if diagnosis else "No formal diagnosis provided"
    }

    # Duration indicators (for chronic conditions)
    for marker in ["month", "months", "year", "years", "weeks"]:
        if marker in text:
            subjective["History_of_Present_Illness"] = (
                "Chronic presentation; symptoms reported for an extended duration."
            )
            break

    # OBJECTIVE
    objective = {
        "General_Observations": "No physical examination data provided in the transcript.",
        "Functional_Assessment": "Functional status inferred from patient statements."
    }

    # ASSESSMENT
    assessment = {
        "Possible_Conditions": diagnosis if diagnosis else ["No formal diagnosis provided"],
        "Severity": "Requires clinical correlation"
    }

    # PLAN
    plan = {
        "Treatment_Recommendations": (
            ", ".join(treatment) if treatment else
            "Clinical evaluation recommended before treatment planning."
        ),
        "Follow_Up": "Follow-up advised with an appropriate medical specialist.",
        "Lifestyle": "Lifestyle modifications may support symptom management."
    }

    return {
        "Subjective": subjective,
        "Objective": objective,
        "Assessment": assessment,
        "Plan": plan
    }
