from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader, TextLoader


def load_document(path: str):
    document_path = Path(path)
    if document_path.suffix.lower() == ".pdf":
        return PyPDFLoader(str(document_path)).load()
    if document_path.suffix.lower() == ".txt":
        return TextLoader(str(document_path), encoding="utf-8").load()
    raise ValueError("Unsupported document format. Use PDF or TXT.")
