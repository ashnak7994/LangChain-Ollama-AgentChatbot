# chatbot_ui.py
import streamlit as st
from agent_chatbot_stable import agent_chat
from simple_chatbot import simple_chat

st.title("LangChain + Ollama Chatbot")

chat_mode = st.radio("Choose chatbot mode:", ["Simple Chatbot", "Agent Chatbot"])

user_input = st.text_input("You:", "")

if st.button("Send"):
    if chat_mode == "Simple Chatbot":
        bot_response = simple_chat(user_input)
    else:
        bot_response = agent_chat(user_input)

    st.markdown(f"**🤖 Bot:** {bot_response}")
