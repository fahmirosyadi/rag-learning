from app.config.llm import setup_llm
from llama_index.core import Settings
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.ollama import OllamaEmbedding

from app.ingestion.pdf_loader import load_pdfs
from app.chunking.sentence_chunker import chunk_documents
from app.retrieval.vector_store import build_index
from app.chat.chatbot import start_chat

setup_llm()

if __name__ == "__main__":
	# 1. Load & chunk documents
	docs = load_pdfs("data/raw")
	nodes = chunk_documents(docs)

	# 2. Configure models
	Settings.embed_model = OllamaEmbedding(
		model_name="nomic-embed-text",
		base_url="http://localhost:11434"
	)

	# Settings.llm = Ollama(
	# 	model="llama3:8b",
	# 	base_url="http://localhost:11434",
	# 	temperature=0
	# )

	# 3. Build index & query engine
	index = build_index(nodes, Settings.embed_model)
	query_engine = index.as_query_engine(
		streaming=True,
		similarity_top_k=3
	)

	# 4. Start chatbot
	start_chat(query_engine, Settings.llm)