from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.pdfgen.canvas import Canvas
from datetime import datetime
import os

def export_pdf(medical_report, sentiment_report, soap_note, output_path="outputs/Medical_Report.pdf"):
    os.makedirs("outputs", exist_ok=True)

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=35,
        leftMargin=35,
        topMargin=30,
        bottomMargin=30
    )

    elements = []
    styles = getSampleStyleSheet()

    # Text styles
    header_style = ParagraphStyle(name="Header", fontSize=16, alignment=TA_CENTER, textColor=colors.white)
    section_header = ParagraphStyle(name="SectionHeader", fontSize=12, textColor=colors.HexColor("#003366"), spaceBefore=10, spaceAfter=6, underlineWidth=1)
    wrap = ParagraphStyle(name="wrap", fontSize=9, leading=11)
    timestamp_style = ParagraphStyle(name="Timestamp", fontSize=9, textColor=colors.grey)

    # Header bar function
    def header(canvas, doc):
        canvas.saveState()
        canvas.setFillColor(colors.HexColor("#003366"))
        canvas.rect(0, A4[1] - 40, A4[0], 40, stroke=0, fill=1)
        canvas.setFillColor(colors.white)
        canvas.setFont("Helvetica-Bold", 16)
        canvas.drawCentredString(A4[0] / 2, A4[1] - 28, "MEDICAL ASSESSMENT REPORT")
        canvas.restoreState()

    doc.build([], onFirstPage=header)
    elements.append(Spacer(1, 60))

    # Date & time
    generated_timestamp = datetime.now().strftime("%d %B %Y • %H:%M")
    elements.append(Paragraph(f"Report generated on: {generated_timestamp}", timestamp_style))
    elements.append(Spacer(1, 14))

    # Medical Information
    elements.append(Paragraph("[ MEDICAL INFORMATION ]", section_header))
    elements.append(HRFlowable(width="100%", thickness=0.7, color=colors.black))
    elements.append(Spacer(1, 6))

    med_data = [
        ["Symptoms", ", ".join(medical_report.get("Symptoms", [])) or "Not specified"],
        ["Reported Diagnosis", ", ".join(medical_report.get("Diagnosis", [])) or "No formal diagnosis provided"],
        ["Current Treatment", ", ".join(medical_report.get("Treatment", [])) or "Not mentioned"],
        ["Prognosis (Observation)", medical_report.get("Prognosis", "Not mentioned")]
    ]

    med_table = Table(med_data, colWidths=[180, 330])
    med_table.setStyle(TableStyle([
        ("GRID", (0,0), (-1,-1), 0.9, colors.grey),
        ("BOX", (0,0), (-1,-1), 1.2, colors.black),
        ("BACKGROUND", (0,0), (-1,0), colors.whitesmoke)
    ]))
    elements.append(med_table)
    elements.append(Spacer(1, 14))

    # Sentiment & Intent
    elements.append(Paragraph("[ SENTIMENT AND INTENT ]", section_header))
    elements.append(HRFlowable(width="100%", thickness=0.7, color=colors.black))
    elements.append(Spacer(1, 6))

    sent_data = [
        ["Sentiment Classification", sentiment_report.get("Sentiment", "Not identified")],
        ["Patient Intent (Narrative-based)", sentiment_report.get("Intent", "Not identified")]
    ]

    sent_table = Table(sent_data, colWidths=[180, 330])
    sent_table.setStyle(TableStyle([
        ("GRID", (0,0), (-1,-1), 0.9, colors.grey),
        ("BOX", (0,0), (-1,-1), 1.2, colors.black),
        ("BACKGROUND", (0,0), (-1,0), colors.whitesmoke)
    ]))
    elements.append(sent_table)
    elements.append(Spacer(1, 14))

    # SOAP Note
    elements.append(Paragraph("[ SOAP NOTE ]", section_header))
    elements.append(HRFlowable(width="100%", thickness=0.7, color=colors.black))
    elements.append(Spacer(1, 6))

    soap_rows = [["Category", "Sub-Category", "Details"]]

    for section, details in soap_note.items():
        for key, value in details.items():
            formatted = ", ".join(value) if isinstance(value, list) else value
            soap_rows.append([section, key, Paragraph(str(formatted), wrap)])

    soap_table = Table(soap_rows, colWidths=[100, 150, 260])
    soap_table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#f2f2f2")),
        ("BOX", (0,0), (-1,-1), 1.2, colors.black),
        ("GRID", (0,0), (-1,-1), 0.9, colors.grey),
        ("VALIGN", (0,0), (-1,-1), "TOP")
    ]))
    elements.append(soap_table)
    elements.append(Spacer(1, 18))

    # Disclaimer
    disclaimer = Paragraph(
        "This report is generated from conversational input for documentation support only. "
        "It is not a medical diagnosis or substitute for professional evaluation.",
        ParagraphStyle(name="disc", fontSize=8, textColor=colors.red)
    )
    elements.append(disclaimer)

    # Build final PDF
    doc.build(elements, onFirstPage=header)
    print(f"PDF generated: {output_path}")
