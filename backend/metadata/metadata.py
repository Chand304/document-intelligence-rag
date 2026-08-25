from pathlib import Path


def get_file_metadata(uploaded_file):
    file_name = uploaded_file.name
    file_size = len(uploaded_file.getvalue())

    file_extension = Path(file_name).suffix

    return {
        "file_name": file_name,
        "file_size": file_size,
        "file_extension": file_extension
    }