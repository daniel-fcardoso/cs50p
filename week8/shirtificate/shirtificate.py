from fpdf import FPDF
import os

name = input("Name: ")

pdf = FPDF()
pdf.add_page()

pdf.set_font("helvetica", "B", 40)
pdf.cell(0, 30, "CS50 Shirtificate", align="C")

image_path = os.path.join(os.path.dirname(__file__), "shirtificate.png")

pdf.image(image_path, x=10, y=60, w=190)

pdf.set_font("helvetica", "B", 24)
pdf.set_text_color(255, 255, 255)

pdf.set_xy(0, 140)
pdf.cell(210, 10, f"{name} took CS50", align="C")

pdf.output("shirtificate.pdf")
