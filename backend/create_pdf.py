from pypdf import PdfWriter
from io import BytesIO
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def create_dummy_pdf(filename="test_resume.pdf"):
    c = canvas.Canvas(filename, pagesize=letter)
    c.drawString(100, 750, "Resume of John Doe")
    c.drawString(100, 730, "Skills: Python, Flask, React, SQL, AWS, Docker")
    c.drawString(100, 710, "Experience: 5 years of backend development.")
    c.save()
    print(f"Created {filename}")

if __name__ == "__main__":
    create_dummy_pdf()
