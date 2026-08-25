# Document Intelligence Tool

A simple AI-based document processing application built with Python and Streamlit.

## Features

- Upload PDF documents
- Save uploaded PDFs
- Extract text from PDFs
- Clean extracted text
- Calculate document statistics
- Display file metadata
- Display extracted text page by page

## Project Structure

```text
document_intelligence/
├── app.py
├── README.md
│
├── backend/
│   ├── pdf/
│   │   └── extractor.py
│   ├── text/
│   │   └── cleaner.py
│   ├── metadata/
│   │   └── metadata.py
│   └── storage/
│       └── storage.py
│
├── frontend/
│   ├── upload.py
│   ├── analysis.py
│   └── display.py
│
└── data/
    ├── uploads/
    └── processed/