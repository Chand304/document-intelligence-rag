def calculate_document_stats(pages):
    total_characters = sum(len(page["text"]) for page in pages)
    total_words = sum(len(page["text"].split()) for page in pages)
    total_paragraphs = sum(
        len([p for p in page["text"].split("\n\n") if p.strip()])
        for page in pages
    )

    return {
        "total_pages": len(pages),
        "total_characters": total_characters,
        "total_words": total_words,
        "total_paragraphs": total_paragraphs
    }