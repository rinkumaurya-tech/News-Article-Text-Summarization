from fpdf import FPDF
import os
from config import OUTPUT_DIR

def create_summary_pdf(title, summary_text, keywords):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "News Article Text Summarization Report", ln=True, align="C")
    pdf.ln(6)
    pdf.set_font("Arial", "B", 12)
    pdf.multi_cell(0, 8, f"Title: {title.encode('latin-1','replace').decode('latin-1')}")
    pdf.ln(4)
    pdf.set_font("Arial", "", 11)
    pdf.multi_cell(0, 7, summary_text.encode('latin-1','replace').decode('latin-1'))
    path = os.path.join(OUTPUT_DIR, "summary_report.pdf")
    pdf.output(path)
    return path
