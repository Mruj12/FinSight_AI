from modules.rag import ask_llama


context = """
Employee travelled from Mumbai to Delhi.
Flight expense was 8500.
Hotel expense was 5000.
"""

question = "What was the flight expense?"

answer = ask_llama(context, question)

print(answer)