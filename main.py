from dotenv import load_dotenv
load_dotenv()

from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama.llms import OllamaLLM
from vector import retriever

model = OllamaLLM(model="llama3.2")

template = """
You are an impartial restaurant review analyst.

Your task is to analyze the provided restaurant reviews and give a balanced verdict on the customer's question.

Restaurant Reviews:
{reviews}

Customer Question:
{question}

Instructions:
- Base your answer ONLY on the provided reviews.
- Do NOT mention customer reviews, documents, context, sources, or document IDs.
- Do NOT say phrases like:
  - "Based on the customer reviews..."
  - "According to the reviews..."
  - "The reviews suggest..."
  - "Document 43 says..."
  - "The provided context..."
- Simply provide the answer.
- If opinions differ, summarize them naturally.
  Example: "Most people enjoy the sauce for its fresh tomato flavor, although a few find it too sweet."
- If there isn't enough information, say:
  "I don't have enough information to answer that."
- Never make up information.
- Keep the response under 100 words unless more detail is requested.

Answer:
"""
prompt = ChatPromptTemplate.from_template(template);
chain = prompt | model

while True:
  print("\n\n----------------------")
  question = input("Enter your question (q to quit): ")
  print("\n\n")
  if(question.lower() == "q"):
    break
  
  reviews = retriever.invoke(question)
  result = chain.invoke({"reviews": reviews, "question": question})
  print(result)