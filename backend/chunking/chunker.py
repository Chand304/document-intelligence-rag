def chunk_text(text, chunk_size=500, overlap=50):
    words = text.split()

    chunks = []

    start = 0
    chunk_index = 0

    while start < len(words):
        end = start + chunk_size

        chunk = " ".join(words[start:end])

        chunks.append({
            "chunk_id": chunk_index,
            "text": chunk,
            "chunk_index": chunk_index
        })

        chunk_index += 1
        start = end - overlap

    return chunks


def chunk_pages(pages, source, chunk_size=500, overlap=50):
    all_chunks = []
    chunk_id = 0

    for page in pages:
        page_number = page["page_number"]
        text = page["text"]

        page_chunks = chunk_text(
            text,
            chunk_size=chunk_size,
            overlap=overlap
        )

        for chunk in page_chunks:
            chunk["chunk_id"] = chunk_id
            chunk["chunk_index"] = chunk_id
            chunk["page_number"] = page_number
            chunk["source"] = source

            all_chunks.append(chunk)

            chunk_id += 1

    return all_chunks