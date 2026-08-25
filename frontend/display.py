import streamlit as st


def display_document_stats(stats):
    st.subheader("Document Statistics")

    st.write(f"Total pages: {stats['total_pages']}")
    st.write(f"Total characters: {stats['total_characters']}")
    st.write(f"Total words: {stats['total_words']}")
    st.write(f"Total paragraphs: {stats['total_paragraphs']}")