# simple_chatbot.py
from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.1:latest")

def simple_chat(user_input):
    response = llm.invoke(user_input)
    return response
