from src.ner_extraction import extract_medical_data
from src.sentiment_analyzer import analyze_sentiment
from src.soap_generator import generate_soap_note
from src.utils import get_user_transcript
from src.pdf_exporter import export_pdf
import json
import os

print("\n================ PHYSICIAN NOTETAKER SYSTEM ================")
print("Enter the doctor-patient transcript. Type END on a new line to finish.\n")

# Step 1: Get transcript from user
transcript = get_user_transcript()

# Step 2: Run extraction modules
medical_report = extract_medical_data(transcript)
sentiment_report = analyze_sentiment(transcript)
soap_note = generate_soap_note(transcript, medical_report)

# Step 3: Display output in terminal (JSON format)

print("\n----------------- MEDICAL REPORT (JSON) -----------------")
print(json.dumps(medical_report, indent=4))

print("\n---------------- SENTIMENT & INTENT (JSON) ---------------")
print(json.dumps(sentiment_report, indent=4))

print("\n--------------------- SOAP NOTE (JSON) -------------------")
print(json.dumps(soap_note, indent=4))


# Step 4: Save JSON output to /outputs folder
os.makedirs("outputs", exist_ok=True)

with open("outputs/medical_report.json", "w") as f:
    json.dump(medical_report, f, indent=4)

with open("outputs/sentiment_report.json", "w") as f:
    json.dump(sentiment_report, f, indent=4)

with open("outputs/soap_note.json", "w") as f:
    json.dump(soap_note, f, indent=4)

print("\nJSON files saved in the 'outputs' folder.")

# Step 5: Optional PDF generation
generate_pdf = input("\nGenerate PDF report? (y/n): ").lower()

if generate_pdf == "y":
    export_pdf(medical_report, sentiment_report, soap_note)
    print("PDF exported to outputs/Medical_Report.pdf")
else:
    print("PDF export skipped.")

print("\nProcess complete. Check the 'outputs' folder for results.\n")
