from fpdf import FPDF
from datetime import datetime

def generate_certificate(farmer, crop, weight, volume, density, grade):

    # Price logic
    price_map = {
        'A': 50,
        'B': 40,
        'C': 30,
        'D': 15
    }

    price = price_map.get(grade, 20)

    pdf = FPDF()
    pdf.add_page()

    # Title
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "Produce Quality Certificate", ln=True, align="C")

    pdf.ln(10)

    # Info
    pdf.set_font("Arial", "", 12)
    pdf.cell(0, 10, f"Farmer Name: {farmer}", ln=True)
    pdf.cell(0, 10, f"Crop Type: {crop}", ln=True)
    pdf.cell(0, 10, f"Date: {datetime.now().strftime('%Y-%m-%d')}", ln=True)

    pdf.ln(10)

    # Sensor Data
    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 10, "Sensor Readings", ln=True)

    pdf.set_font("Arial", "", 12)
    pdf.cell(0, 10, f"Weight: {weight} g", ln=True)
    pdf.cell(0, 10, f"Volume: {volume} cm3", ln=True)
    pdf.cell(0, 10, f"Density: {round(density,3)} g/cm3", ln=True)

    pdf.ln(10)

    # Results
    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 10, "Analysis Result", ln=True)

    pdf.set_font("Arial", "", 12)
    pdf.cell(0, 10, f"Grade: {grade}", ln=True)
    pdf.cell(0, 10, f"Recommended Price: INR {price} per kg", ln=True)

    pdf.ln(20)

    pdf.set_font("Arial", "I", 10)
    pdf.cell(0, 10, "This certificate is system generated.", ln=True)

    pdf.output("certificate.pdf")

    print("✅ Certificate generated")

# Example usage
generate_certificate(
    farmer="Ramesh Kumar",
    crop="Tomato",
    weight=150,
    volume=200,
    density=150/200,
    grade="B"
)

