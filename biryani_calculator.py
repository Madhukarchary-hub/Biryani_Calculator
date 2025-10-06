# biryani_calculator.py

from ingredients import base_ingredients
from utils import generate_pdf

def scale_ingredients(servings, spice_level, base_servings=4):
    """Scale ingredient quantities based on servings and spice level."""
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


def display_recipe(ingredients, servings, spice_level):
    print(f"\n Hyderabadi Chicken Biryani Recipe for {servings} servings ({spice_level.upper()} spice) \n")
    for category, items in ingredients.items():
        print(f"\n--- {category} ---")
        for name, qty in items.items():
            print(f"{name}: {qty}")
    print("\nEnjoy your delicious Biryani!")


if __name__ == "__main__":
    print("🍴 Hyderabadi Biryani Ingredient Calculator 🍴")

    try:
        servings = int(input("Enter number of servings (minimum 4): "))
        if servings < 4:
            print("Please enter 4 or more servings.")
        else:
            spice_level = input("Choose spice level (mild / medium / spicy): ").lower()
            if spice_level not in ["mild", "medium", "spicy"]:
                spice_level = "medium"
                print("Invalid input. Defaulting to 'medium' spice level.")

            scaled = scale_ingredients(servings, spice_level)
            display_recipe(scaled, servings, spice_level)

            # Generate PDF
            pdf_file = generate_pdf(scaled, servings, spice_level)
            print(f"\n Recipe PDF generated: {pdf_file}")

    except ValueError:
        print("Please enter a valid number.")

