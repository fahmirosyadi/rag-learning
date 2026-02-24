from llama_index.llms.ollama import Ollama
from llama_index.core import Settings

def setup_llm():
	Settings.llm = Ollama(
		model="llama3:8b-instruct-q4_K_M",
		# model="llama3:8b",
		base_url="http://localhost:11434",
		temperature=0,
		request_timeout=300.0,  # ⬅️ IMPORTANT
		system_prompt=(
			"You are an information extraction assistant. "
			"Extract ALL relevant facts from the context. "
			"Do not be overly brief."
    )
	)