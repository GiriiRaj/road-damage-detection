import os
import pandas as pd
import json
from datetime import datetime
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

REPORT_DIR = "outputs/reports"
os.makedirs(REPORT_DIR, exist_ok=True)

styles = getSampleStyleSheet()

def generate_reports(data):

    pd.DataFrame(data).to_csv(f"{REPORT_DIR}/report.csv", index=False)

    with open(f"{REPORT_DIR}/report.json", "w") as f:
        json.dump(data, f, indent=4)

    pdf_path = f"{REPORT_DIR}/report.pdf"
    doc = SimpleDocTemplate(pdf_path)
    content = []

    total = len(data)
    high = sum(1 for d in data if d["severity"] == "HIGH")
    high_priority = sum(1 for d in data if d["priority_label"] == "HIGH")

    content.append(Paragraph("Pothole Detection Report", styles["Title"]))
    content.append(Spacer(1, 10))
    content.append(Paragraph(f"Total Potholes: {total}", styles["Normal"]))
    content.append(Paragraph(f"High Severity: {high}", styles["Normal"]))
    content.append(Paragraph(f"High Priority Zones: {high_priority}", styles["Normal"]))
    content.append(Paragraph(f"Generated: {datetime.now()}", styles["Normal"]))

    doc.build(content)