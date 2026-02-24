from llama_index.core.node_parser import SentenceSplitter
from llama_index.core import Document
from app.chunking.text_cleaner import clean_text

def chunk_documents(documents):
    cleaned_docs = []

    for doc in documents:
        cleaned_text = clean_text(doc.text)

        cleaned_docs.append(
            Document(
                text=cleaned_text,
                metadata=doc.metadata
            )
        )

    splitter = SentenceSplitter(
        chunk_size=512,
        chunk_overlap=64
    )

    return splitter.get_nodes_from_documents(cleaned_docs)