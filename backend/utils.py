import os

def list_pdfs(folder_path):
    """Return a list of all PDF file paths in a folder."""
    return [
        os.path.join(folder_path, f)
        for f in os.listdir(folder_path)
        if f.lower().endswith(".pdf")
    ]
