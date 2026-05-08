from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfform
from reportlab.lib.pagesizes import LETTER

def create_signature_form(filename):
    c = canvas.Canvas(filename, pagesize=LETTER)

    # Add some instructional text
    c.setFont("Helvetica", 12)
    c.drawString(100, 700, "Agreement Document")
    c.drawString(100, 680, "Please provide signatures in the fields below:")

    # Define Signature Field 1
    c.drawString(100, 550, "Signature of First Party:")
    # x, y, width, height
    pdfform.signature(c, "sig_1", 100, 500, 200, 40)

    # Define Signature Field 2
    c.drawString(100, 400, "Signature of Second Party:")
    pdfform.signature(c, "sig_2", 100, 350, 200, 40)

    c.save()
    print(f"Success: {filename} created.")

if __name__ == "__main__":
    create_signature_form("signature_form.pdf")
