from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os, datetime

def create_pdf(itinerary_text):
    if not os.path.exists("generated_files"):
        os.makedirs("generated_files")

    filename = f"itinerary_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    filepath = os.path.join("generated_files", filename)
    
    c = canvas.Canvas(filepath, pagesize=letter)
    text_obj = c.beginText(40, 750)
    text_obj.setFont("Helvetica", 11)
    
    for line in itinerary_text.split('\n'):
        text_obj.textLine(line)
    
    c.drawText(text_obj)
    c.save()
    
    return filepath
