def map_images_to_sections(text, images):
    sections = {
        "Bathroom": [],
        "Balcony": [],
        "Terrace": [],
        "External Wall": []
    }

    for img in images:
        if "bathroom" in text.lower():
            sections["Bathroom"].append(img)
        elif "balcony" in text.lower():
            sections["Balcony"].append(img)
        elif "terrace" in text.lower():
            sections["Terrace"].append(img)
        else:
            sections["External Wall"].append(img)

    return sections