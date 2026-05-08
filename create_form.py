from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import LETTER

def create_signature_form(filename):
    c = canvas.Canvas(filename, pagesize=LETTER)

    # Add some instructional text
    c.setFont("Helvetica", 12)
    c.drawString(100, 700, "Agreement Document")
    c.drawString(100, 680, "Please provide signatures in the fields below:")

    # Define Signature Field 1
    c.drawString(100, 550, "Signature of First Party:")
    c.acroForm.signature(
        name="sig_1",
        x=100, y=500, width=200, height=40,
    )

    # Define Signature Field 2
    c.drawString(100, 400, "Signature of Second Party:")
    c.acroForm.signature(
        name="sig_2",
        x=100, y=350, width=200, height=40,
    )

    c.save()
    print(f"Success: {filename} created.")

if __name__ == "__main__":
    create_signature_form("signature_form.pdf")
