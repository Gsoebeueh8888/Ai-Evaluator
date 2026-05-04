from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def create_report(data, path="report.pdf"):
    doc = SimpleDocTemplate(path)
    styles = getSampleStyleSheet()

    content = []
    content.append(Paragraph("AI Evaluation Report", styles["Title"]))

    for q in data.get("questions", []):
        content.append(Paragraph(f"{q['question']} - {q['marks']} marks", styles["Normal"]))
        content.append(Paragraph(q["feedback"], styles["Normal"]))

    content.append(Paragraph(f"Total: {data.get('total')}/{data.get('out_of')}", styles["Heading2"]))
    content.append(Paragraph(data.get("overall_feedback", ""), styles["Normal"]))

    doc.build(content)
    return path