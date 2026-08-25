
import streamlit as st

from backend.pdf.extractor import extract_text_from_pdf
from backend.metadata.metadata import get_file_metadata
from backend.chunking.chunker import chunk_pages
from backend.embeddings.embedder import generate_embedding, generate_embeddings
from backend.storage.vector_store import save_embeddings, load_embeddings

from frontend.upload import upload_pdf
from frontend.analysis import calculate_document_stats
from frontend.display import display_document_stats


# =========================================================
# PAGE TITLE
# =========================================================

st.title("Document Intelligence Tool")


# =========================================================
# PDF UPLOAD
# =========================================================

uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"],
    key="pdf_uploader"
)


# =========================================================
# PROCESS PDF
# =========================================================

if uploaded_file is not None:

    st.success("PDF uploaded successfully!")


    # =====================================================
    # SAVE PDF
    # =====================================================

    file_path = upload_pdf(uploaded_file)


    # =====================================================
    # METADATA
    # =====================================================

    metadata = get_file_metadata(uploaded_file)

    st.subheader("Document Metadata")

    st.write(f"File name: {metadata['file_name']}")
    st.write(f"File size: {metadata['file_size']} bytes")
    # st.write(f"File type: {metadata['extension']}")


    # =====================================================
    # EXTRACT TEXT
    # =====================================================

    pages = extract_text_from_pdf(uploaded_file)

    st.subheader("Document Information")

    st.write(f"Total pages: {len(pages)}")


    # =====================================================
    # DOCUMENT STATISTICS
    # =====================================================

    stats = calculate_document_stats(pages)

    display_document_stats(stats)


    # =====================================================
    # CHUNKING
    # =====================================================

    chunks = chunk_pages(
        pages,
        uploaded_file.name
    )

    st.subheader("Document Chunks")

    st.write(f"Total chunks: {len(chunks)}")


    # =====================================================
    # GENERATE EMBEDDINGS
    # =====================================================

    embedded_chunks = generate_embeddings(chunks)

    st.success("Embeddings generated successfully!")


    # Show embedding size

    if embedded_chunks:

        if "embedding" in embedded_chunks[0]:

            st.write(
                f"Embedding vector length: "
                f"{len(embedded_chunks[0]['embedding'])}"
            )


    # =====================================================
    # SAVE EMBEDDINGS
    # =====================================================

    save_embeddings(embedded_chunks)

    st.success("Embeddings saved successfully!")


    # =====================================================
    # LOAD EMBEDDINGS
    # =====================================================

    stored_embeddings = load_embeddings()

    st.write(
        f"Stored embeddings loaded: "
        f"{len(stored_embeddings)}"
    )


    # =====================================================
    # ASK QUESTION
    # =====================================================

    st.subheader("Ask a question about your document")

    query = st.text_input(
        "Enter your question:",
        key="document_question"
    )


    if query:

        # =================================================
        # QUERY EMBEDDING
        # =================================================

        query_embedding = generate_embedding(query)

        st.write(
            f"Query vector length: "
            f"{len(query_embedding)}"
        )


        # =================================================
        # SIMILARITY SEARCH
        # =================================================

        results = []


        for item in stored_embeddings:

            # Get stored chunk embedding
            chunk_embedding = item["embedding"]


            # Calculate cosine-style dot-product similarity
            similarity = sum(
                a * b
                for a, b in zip(
                    query_embedding,
                    chunk_embedding
                )
            )


            results.append({
                "chunk_id": item["chunk_id"],
                "chunk_index": item["chunk_index"],
                "page_number": item["page_number"],
                "source": item["source"],
                "text": item["text"],
                "similarity": similarity
            })


        # =================================================
        # SORT RESULTS
        # =================================================

        results = sorted(
            results,
            key=lambda x: x["similarity"],
            reverse=True
        )


        # =================================================
        # TOP 5 RESULTS
        # =================================================
        results = [
        result
        for result in results
        if result["similarity"] >= 0.10        ]
        if not results:
           st.warning(
            "No sufficiently relevant information was found "
            "in the document."
                   )
        results = results[:5]


        # =================================================
        # RETRIEVED CHUNKS
        # =================================================

        st.subheader("Retrieved Chunks")


        for result in results:

            st.write(
                f"### Chunk {result['chunk_index'] + 1}"
            )

            st.write(
                f"Similarity: "
                f"{result['similarity']:.4f}"
            )

            st.write(
                f"Page: "
                f"{result['page_number']}"
            )

            st.write(
                f"Source: "
                f"{result['source']}"
            )

            st.text(
                result["text"]
            )

            st.divider()


        # =================================================
        # COMBINE RETRIEVED CHUNKS
        # =================================================

        context = "\n\n".join(
            result["text"]
            for result in results
        )


        # =================================================
        # SHOW COMBINED CONTEXT
        # =================================================

        st.subheader("Combined Context")

        st.text(context)
