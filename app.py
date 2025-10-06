import streamlit as st
from ingredients import base_ingredients
from utils import generate_pdf
from procedure import procedure_steps
import os

# --- Helper functions ---
def scale_ingredients(servings, spice_level, base_servings=4):
    scale = servings / base_servings
    scaled = {}
    for category, items in base_ingredients.items():
        scaled[category] = {}
        for name, qty in items.items():
            if isinstance(qty, dict):
                value = qty.get(spice_level, qty.get("medium"))
                scaled[category][name] = round(value * scale, 2)
            elif isinstance(qty, (int, float)):
                scaled[category][name] = round(qty * scale, 2)
            else:
                scaled[category][name] = qty
    return scaled


# --- Streamlit UI ---
st.set_page_config(page_title="Hyderabadi Biryani Calculator", page_icon="🍗")
st.title("🍗 Hyderabadi Chicken Biryani Calculator")

st.write("Enter the number of servings and spice level to get your perfect Biryani recipe!")

# Inputs
servings = st.number_input("Number of servings", min_value=4, step=1, value=4)
spice_level = st.selectbox("Choose spice level", ["mild", "medium", "spicy"])

# Generate recipe
if st.button("Generate Recipe"):
    scaled = scale_ingredients(servings, spice_level)
    st.success(f"Recipe generated for {servings} servings ({spice_level.upper()} spice)!")

    # Display ingredients
    for category, items in scaled.items():
        st.subheader(category)
        for name, qty in items.items():
            st.write(f"**{name}**: {qty}")

    # Display procedure
    st.subheader("🧾 Cooking Procedure")
    for step in procedure_steps:
        st.write(step.encode("ascii", "ignore").decode())  # remove emojis for safety

    # Generate and offer PDF download
    pdf_path = generate_pdf(scaled, servings, spice_level)
    if pdf_path and os.path.exists(pdf_path):
        with open(pdf_path, "rb") as f:
            st.download_button(
                label="📄 Download Recipe PDF",
                data=f,
                file_name=os.path.basename(pdf_path),
                mime="application/pdf"
            )
