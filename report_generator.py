from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image,
    Table, TableStyle, PageBreak
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch


def generate_pdf(report_text, image_sections, output="outputs/final_ddr.pdf"):
    doc = SimpleDocTemplate(output, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    # ------------------ COVER PAGE ------------------
    try:
        logo = Image("assets/logo.png", width=2*inch, height=1*inch)
        elements.append(logo)
    except:
        pass

    elements.append(Spacer(1, 20))

    elements.append(Paragraph(
        "<b>DETAILED DIAGNOSTIC REPORT (DDR)</b>",
        styles["Title"]
    ))

    elements.append(Spacer(1, 30))

    elements.append(Paragraph(
        "Prepared By: UrbanRoof AI System",
        styles["Normal"]
    ))
    elements.append(Paragraph(
        "Date: Auto Generated",
        styles["Normal"]
    ))

    elements.append(PageBreak())

    # ------------------ MAIN CONTENT ------------------
    lines = report_text.split("\n")

    for line in lines:
        line = line.strip()

        if not line:
            continue

        # SECTION HEADINGS
        if "SECTION" in line.upper():
            elements.append(Spacer(1, 15))
            elements.append(Paragraph(f"<b>{line}</b>", styles["Heading1"]))
            elements.append(Spacer(1, 10))

        # SUB HEADINGS
        elif any(line.startswith(f"{i}.") for i in range(1, 10)):
            elements.append(Paragraph(f"<b>{line}</b>", styles["Heading3"]))
            elements.append(Spacer(1, 8))

        else:
            elements.append(Paragraph(line, styles["Normal"]))
            elements.append(Spacer(1, 6))

    # ------------------ TABLE (CLIENT DETAILS) ------------------
    elements.append(PageBreak())
    elements.append(Paragraph("<b>Client Details</b>", styles["Heading2"]))
    elements.append(Spacer(1, 10))

    table_data = [
        ["Field", "Details"],
        ["Client Name", "Not Available"],
        ["Address", "Not Available"],
        ["Inspection Date", "Not Available"],
        ["Inspector", "Not Available"],
    ]

    table = Table(table_data, colWidths=[2.5*inch, 3.5*inch])

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("PADDING", (0, 0), (-1, -1), 8),
    ]))

    elements.append(table)

    # ------------------ IMAGE SECTION ------------------
    elements.append(PageBreak())
    elements.append(Paragraph("<b>Visual References</b>", styles["Heading1"]))
    elements.append(Spacer(1, 15))

    img_count = 1

    for section, imgs in image_sections.items():
        elements.append(Paragraph(f"<b>{section}</b>", styles["Heading2"]))
        elements.append(Spacer(1, 10))

        if imgs:
            for img in imgs[:2]:
                try:
                    elements.append(Paragraph(f"Image {img_count}", styles["Normal"]))
                    elements.append(Image(img, width=5*inch, height=3*inch))
                    elements.append(Spacer(1, 10))
                    img_count += 1
                except:
                    elements.append(Paragraph("Image Not Available", styles["Normal"]))
        else:
            elements.append(Paragraph("Image Not Available", styles["Normal"]))

        elements.append(Spacer(1, 20))

    doc.build(elements)

    return output