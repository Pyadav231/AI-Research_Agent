# pdf_generator.py
# This file creates PDF reports from AI generated text

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

def save_pdf(topic, report):

    # create reports folder if not exists
    os.makedirs("reports", exist_ok=True)

    file_path = f"reports/{topic.replace(' ','_')}.pdf"

    # create PDF canvas
    c = canvas.Canvas(file_path, pagesize=letter)

    text = c.beginText(40, 750)
    text.setFont("Helvetica", 11)

    # split report into lines
    for line in report.split("\n"):
        text.textLine(line)

    c.drawText(text)
    c.save()

    return file_path