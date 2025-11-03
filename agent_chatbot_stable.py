# agent_chatbot_stable.py
from langchain_community.chat_models import ChatOllama
from langchain_community.tools.ddg_search.tool import DuckDuckGoSearchRun
from langchain_core.tools import Tool
import requests

# Step 1: Initialize LLM (Ollama)
llm = ChatOllama(model="llama3.1")

# Step 2: Define tools
def get_weather(city: str):
    """Get weather info for a city."""
    try:
        response = requests.get(f"https://wttr.in/{city}?format=3")
        return response.text
    except Exception as e:
        return f"Couldn't fetch weather: {e}"

search = DuckDuckGoSearchRun()

tools = [
    Tool(
        name="Get Weather",
        func=get_weather,
        description="Use this tool to get weather info for a city."
    ),
    Tool(
        name="Web Search",
        func=search.run,
        description="Use this tool to search the web for information."
    )
]

# Step 3: Define a basic decision logic
def agent_chat(user_input):
    """Simple agent logic to choose which tool to use."""
    try:
        text = user_input.lower()
        if "weather" in text:
            city = text.split("in")[-1].strip() if "in" in text else text
            return f"🌤️ {get_weather(city)}"
        elif "search" in text or "find" in text or "who is" in text or "what is" in text:
            result = search.run(user_input)
            return f"🔍 Web Search Result:\n{result}"
        else:
            response = llm.invoke(user_input)
            return response.content
    except Exception as e:
        return f"⚠️ Error: {e}"
