from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate


template = """
Answer the question below

Here is the conversation history:{context}

Question: {question}

Answer:
"""

model = OllamaLLM(model="llama3.2")
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

def handle_convo():
  context = ""
  print("Welcome Angi")
  while True:
    user_input = input("Angi: ")
    if user_input.lower() in ["exit", "quit"]:
      print("Hope to see you again soon!")
      break
    result = chain.invoke({"context": "", "question": user_input})
    print("Bot: ", result)
    context += f"Angi: {user_input}\nBot: {result}\n"

if __name__ == "__main__":
  handle_convo()