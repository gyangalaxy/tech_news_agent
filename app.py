import streamlit as st
from graph import graph
from datetime import datetime

st.set_page_config(page_title="Tech News Analyst", layout="wide")

st.title("🤖 HackerNews AI Analyst")

if "chat" not in st.session_state:
    st.session_state.chat = []

for msg in st.session_state.chat:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Ask about tech trends...")

if prompt:

    st.session_state.chat.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    result = graph.invoke(
        {"user_input": prompt}
    )

    response = result["response"]

    with st.chat_message("assistant"):
        st.markdown(response)

    st.session_state.chat.append(
        {"role": "assistant", "content": response}
    )

    st.caption(f"⏱ {datetime.now().strftime('%H:%M:%S')}")