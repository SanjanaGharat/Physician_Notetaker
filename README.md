# 🩺 **PHYSICIAN NOTETAKER SYSTEM**

### *Automated Medical Report & SOAP Note Generator*

**Author:** *Sanjana Sajan Gharat*<br>
**Email:** *[sanjanagharat16@gmail.com](mailto:sanjanagharat16@gmail.com)*<br>
**Registration Number:** *22BCE11063* 

---

## 📌 **Assignment Overview**

This project is developed as part of the course assignment to design and implement a system that:

* Accepts doctor–patient conversation transcripts
* Extracts meaningful clinical information
* Generates a **SOAP medical note**
* Outputs results in both **JSON & PDF format**

The primary goal is to **simulate a clinical documentation assistant** and demonstrate how **NLP can structure unorganized medical dialogue** into a standard medical reporting format.

This fulfills the assignment requirement for:

* Transcript → Structured Mapping
* NLP-based Report Generation
* Automated SOAP Note Creation
* Scalability to ML / BERT-based systems

---

## 🧠 **What the System Does**

| Module              | Function                                   |
| ------------------- | ------------------------------------------ |
| Transcript Input    | Takes multi-line user input until `END`    |
| Symptom Extraction  | Rule-based keyword mapping from transcript |
| Sentiment Detection | Classifies emotional & intent context      |
| SOAP Note Generator | Subjective, Objective, Assessment, Plan    |
| PDF Exporter        | Generates formatted medical report         |
| Outputs             | Saves JSON + PDF to `/outputs` folder      |

---

## 🚀 **Key Features**

* Rule-based NLP pipeline (no diagnosis prediction)
* Ethical reporting (no medical claims / hallucinations)
* Timestamped professional PDF report
* Ready for ML model integration (BERT, SciSpaCy, T5)
* Fully offline, no internet required


---

## 🛠️ **Tech Stack**

* **Python 3**
* **ReportLab** (PDF generation)
* Rule-based NLP (keyword mapping)
* JSON for structured data interchange

---

## 📦 **Installation**


### 1. Install Requirement

```
pip install -r requirements.txt
```

### 2. Run Application

```
python main.py
```

---

## 📥 **Example Input**

```
Doctor: Tell me how you are feeling.
Patient: I feel weak and tired for weeks. My knees hurt, and sometimes I feel dizzy.
END
```

## 📤 **Example JSON Output (SOAP)**

```json
{
  "Subjective": {
    "Chief_Complaint": "Fatigue / Weakness, Body ache",
    "History_of_Present_Illness": "Chronic presentation; symptoms reported for an extended duration.",
    "Associated_Symptoms": ["Fatigue / Weakness", "Body ache"],
    "Relevant_Medical_History": "No formal diagnosis provided"
  }
}
```

📍 The full result is saved into `outputs/`

---

## 📄 **Folder Structure**

```
PHYSICIAN-NOTETAKER/
│
├── data/
│   └── sample_transcript.txt          # Sample doctor–patient conversation
│
├── docs/
│   ├── Medical_NLP_Summarization.md
│   │     # Answer to assignment questions 
│   │     # - Mapping medical transcripts into structured format
│   │     # - Handling ambiguous or missing medical data
│   │
│   ├── Sentiment&Intent_Analysis.md
│   │     # Answer to assignment questions 
│   │     # - Fine-tuning BERT for medical sentiment detection
│   │     # - Datasets for healthcare-specific sentiment analysis
│   │
│   └── SOAP_Note_Generation.md
│         # Answer to assignment questions 
│         # - Automated SOAP note generation
│         # - Rule-based and deep-learning techniques for accuracy improvement
│
│
├── outputs/
│   ├── medical_report.json            # Extracted medical information
│   ├── sentiment_report.json          # Sentiment and intent output
│   ├── soap_note.json                 # Generated SOAP note
│   └── Medical_Report.pdf             # Final formatted PDF report
│
├── src/
│   ├── ner_extraction.py              # Symptom, condition, medication extraction
│   ├── sentiment_analyzer.py          # Rule-based sentiment & intent detection
│   ├── soap_generator.py              # SOAP note generation logic
│   ├── pdf_exporter.py                # PDF report formatting and export
│   └── utils.py                       # Transcript input handling
│
├── main.py                            # Application entry point
├── requirements.txt                   # Project dependencies
└── README.md                          # Project documentation

```

---

## ⚙️ **System Workflow**

```
Transcript → NLP Processing → Medical Extraction → SOAP Note → JSON + PDF
```

📌 No ML model is used for prediction — **by design**, to ensure clinical safety.


---



## ⚖️ **Ethical Considerations**

* The system does **not** diagnose or prescribe
* No hallucinated clinical assertions
* Intended for academic demonstration


