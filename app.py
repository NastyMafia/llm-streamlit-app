import streamlit as st
import requests
import os

st.title("Free LLM Chat (Groq API)")
st.write("Powered by Llama 3 70B (Free)")

API_KEY = st.secrets["GROQ_API_KEY"]

user_input = st.text_input("Your message")

if st.button("Send"):
    if not user_input:
        st.warning("Type something!")
    else:
        with st.spinner("Thinking..."):
            url = "https://api.groq.com/openai/v1/chat/completions"

            headers = {
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            }

            data = {
                "model": "llama-3.1-8b-instant",
                "messages": [
                    {"role": "user", "content": user_input}
                ]
            }

            response = requests.post(url, headers=headers, json=data).json()
            reply = response["choices"][0]["message"]["content"]

            st.write("### Response")
            st.write(reply)