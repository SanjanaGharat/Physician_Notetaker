## **📍Q1: How would you handle ambiguous or missing medical data in the transcript?**

When working with medical transcripts, it is common that the information provided by the patient is incomplete, unclear, or non-specific. In such cases, the system must avoid making assumptions and should instead mark the data appropriately. In my approach, the handling strategy is based on three principles:

1. **No Assumptions**
   If the transcript does not explicitly mention a diagnosis, the system reports it as:
   *“No formal diagnosis provided”*.
   This avoids accidental misrepresentation of a medical condition.

2. **Fallback Placeholders**
   For fields where information is expected but not present, placeholders are used to indicate this, such as:
   *“Not clearly stated”*, *“Not mentioned”*, or *“Requires further clinical clarification”*.
   This signals to a medical professional that additional history is required.

3. **Context-Based Inference (Non-Diagnostic)**
   The system may interpret context that suggests severity or chronicity (example: keywords like *“months”*, *“years”*) but it will not conclude a diagnosis. Instead, it updates the note to reflect the context, e.g.:
   **“Chronic presentation; symptoms ongoing for an extended duration.”**

This method ensures safety and transparency without crossing the line into clinical decision-making. Overall, the guiding idea is:
**If information is incomplete, acknowledge it instead of filling the gaps.**

---

## **📍Q2: What pre-trained NLP models would you use for medical summarization?**

For medical summarization, general language models are not ideal because they are trained on everyday English and may misinterpret clinical language. Instead, domain-adapted transformer models are more suitable. The following models are generally preferred:

| Model                       | Reason for Selection                                                                                                         |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| **ClinicalT5**              | A T5 model trained on clinical notes, suitable for summarizing patient narratives into SOAP-style sections.                  |
| **BioBART / BioBART-Large** | Adapted from BART and trained on biomedical literature, helpful for condensing longer medical records.                       |
| **ClinicalBERT**            | Best for classification and context understanding; can be used in a hybrid pipeline before summarization.                    |
| **SciSpaCy Models**         | Not generative, but very useful for extracting clinical entities (diseases, anatomy, medication names) before summarization. |

If I were to select only one, **ClinicalT5** would be my first choice, as its architecture is already suitable for sequence-to-sequence summarization and can generate structured outputs when fine-tuned on SOAP-style datasets.

---

# 📍 **Final Note**

> The current system does not implement these models, but the project architecture and code comments indicate where they could be integrated. This ensures the assignment requirements regarding future scalability and model selection are addressed without performing full model training.

