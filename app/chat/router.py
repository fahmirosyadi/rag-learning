from llama_index.llms.ollama import Ollama

llm = Ollama(
	model="llama3:8b",
	base_url="http://localhost:11434",
	temperature=0
)

def classify_intent(text: str) -> str:
	prompt = (
		"Classify the user intent into one word:\n"
		"- greeting\n"
		"- question\n\n"
		f"User input: {text}\n"
		"Intent:"
	)

	response = llm.complete(prompt)
	return response.text.strip().lower()