def clean_text(text):
    text = text.strip()
    text = " ".join(text.split())

    return text