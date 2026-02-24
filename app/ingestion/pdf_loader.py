from pathlib import Path
from llama_index.core import SimpleDirectoryReader

def load_pdfs(pdf_dir: str):
    """
    Load all PDFs from a directory and return documents.
    """
    pdf_path = Path(pdf_dir)

    if not pdf_path.exists():
        raise FileNotFoundError(f"Directory not found: {pdf_dir}")

    reader = SimpleDirectoryReader(
        input_dir=pdf_dir,
        required_exts=[".pdf"],
        recursive=False
    )

    documents = reader.load_data()
    return documents