from app.config.prompts import SYSTEM_PROMPT, ROUTER_PROMPT

def start_chat(query_engine, llm):
	print("\n🤖 RAG Chatbot ready. Type 'exit' to quit.\n")

	while True:
		user_input = input("You: ").strip()

		if user_input.lower() in ("exit", "quit"):
			print("👋 Goodbye!")
			break

		decision = llm.complete(
			f"{ROUTER_PROMPT}\n{user_input}\nAnswer:"
		).text.strip().upper()

		print("\n🤖 Assistant:")

		if decision == "NO":
			stream = llm.stream_complete(
				f"{SYSTEM_PROMPT}\nUser: {user_input}\nAssistant:"
			)

			for chunk in stream:
				print(chunk.delta, end="", flush=True)

		else:
			response = query_engine.query(user_input)
			
			for token in response.response_gen:
				print(token, end="", flush=True)

		print("\n")