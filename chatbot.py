from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv(".env")

# Set-up streamlit page
st.set_page_config(
    page_title = "AI Chatbot",
    page_icon = "🤖",
    layout = "centered"
)
st.title("🌐 Generative AI ChatBot")


# creating a session to save all the chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# initialize llm
llm = ChatGroq(model = "openai/gpt-oss-20b", temperature = 0)

for message in st.session_state.chat_history:
    st.chat_message(message["role"]).markdown(message["content"])

# user input
user_prompt = st.chat_input("Ask Chatbot...")

if user_prompt:
    #user prompt displayed and save in the chat history
    st.chat_message("user").markdown(user_prompt)

    st.session_state.chat_history.append({"role": "user", "content":user_prompt})

    # get the response
    response = llm.invoke(
        input = [{"role":"system",
                  "content":"You are a helpful assistant"},
                 *st.session_state.chat_history]
    )

    assistant_response = response.content

    #display the response
    st.chat_message("assistant").markdown(assistant_response)

    # save the response
    st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})













