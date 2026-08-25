from pathlib import Path


def save_uploaded_file(uploaded_file):
    project_folder = Path(__file__).resolve().parent.parent.parent
    upload_folder = project_folder / "data" / "uploads"

    upload_folder.mkdir(parents=True, exist_ok=True)

    file_path = upload_folder / uploaded_file.name

    with open(file_path, "wb") as file:
        file.write(uploaded_file.getbuffer())

    return file_path