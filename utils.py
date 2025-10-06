# utils.py

from fpdf import FPDF
import os
from procedure import procedure_steps  # <-- Import your new steps

def generate_pdf(ingredients, servings, spice_level, output_folder="outputs"):
    """Generate a PDF file for the scaled Biryani recipe."""

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    filename = f"Hyderabadi_Biryani_{servings}_servings_{spice_level}.pdf"
    filepath = os.path.join(output_folder, filename)

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "Hyderabadi Chicken Biryani Recipe", ln=True, align="C")

    pdf.set_font("Arial", "", 12)
    pdf.cell(0, 10, f"\nServings: {servings} | Spice Level: {spice_level.capitalize()}", ln=True)

    # --- Ingredients ---
    for category, items in ingredients.items():
        pdf.set_font("Arial", "B", 14)
        pdf.cell(0, 10, f"\n{category}", ln=True)

        pdf.set_font("Arial", "", 12)
        for name, qty in items.items():
            pdf.multi_cell(0, 8, f" - {name}: {qty}")

    # --- Cooking Procedure ---
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "\nCooking Procedure", ln=True)

    pdf.set_font("Arial", "", 12)
    for step in procedure_steps:
        # remove emojis (FPDF encoding limitation)
        clean_step = step.encode("ascii", "ignore").decode()
        pdf.multi_cell(0, 8, clean_step)

    pdf.cell(0, 10, "\nEnjoy your delicious Hyderabadi Biryani!", ln=True)

    pdf.output(filepath)
    print(f"PDF successfully saved at: {filepath}")
    return filepath
