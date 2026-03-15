import streamlit as st
from graph import graph
from datetime import datetime
import time
import pandas as pd

st.set_page_config(
    page_title="Tech News Analyst",
    page_icon="🤖",
    layout="wide"
)

# ---------------------------
# CSS
# ---------------------------
st.markdown(
    """
    <style>
    .user-msg {background-color:#DCF8C6; padding:10px; border-radius:10px; margin:5px 0;}
    .assistant-msg {background-color:#E8E8E8; padding:10px; border-radius:10px; margin:5px 0;}
    .timestamp {font-size:0.7em; color:gray; text-align:right;}
    .sidebar .stExpander {max-height: 70vh; overflow-y: auto;}
    </style>
    """, unsafe_allow_html=True
)

st.title("🤖 HackerNews AI Analyst")

# ---------------------------
# Session state
# ---------------------------
if "chat" not in st.session_state:
    st.session_state.chat = []

if "reasoning_history" not in st.session_state:
    st.session_state.reasoning_history = {}

if "timeline" not in st.session_state:
    st.session_state.timeline = []

# ---------------------------
# Placeholders
# ---------------------------
chat_placeholder = st.container()
sidebar_placeholder = st.sidebar.container()

# ---------------------------
# Render chat
# ---------------------------
def render_chat():
    chat_placeholder.empty()
    for msg in st.session_state.chat:
        if msg["role"] == "user":
            chat_placeholder.markdown(
                f'<div class="user-msg">{msg["content"]}'
                f'<div class="timestamp">{msg["timestamp"]}</div></div>',
                unsafe_allow_html=True
            )
        else:
            chat_placeholder.markdown(
                f'<div class="assistant-msg">{msg["content"]}'
                f'<div class="timestamp">{msg["timestamp"]}</div></div>',
                unsafe_allow_html=True
            )
            if msg.get("reasoning"):
                with st.expander("🧠 Inline Reasoning"):
                    for node, val in msg["reasoning"].items():
                        st.markdown(f"**🔹 Step: {node}**")
                        st.json(val)

# ---------------------------
# Render sidebar
# ---------------------------
def render_sidebar():
    sidebar_placeholder.empty()
    sidebar_placeholder.header("🧠 Reasoning History & Timeline")
    
    # Timeline visualization
    if st.session_state.timeline:
        df = pd.DataFrame(st.session_state.timeline)
        # Calculate duration for hover
        df["duration_sec"] = (df["end_time"] - df["start_time"]).dt.total_seconds()
        st.bar_chart(df.set_index("node")["duration_sec"])
    
    # Detailed reasoning
    for node, val in st.session_state.reasoning_history.items():
        with st.sidebar.expander(f"Step: {node}", expanded=False):
            st.json(val)

# ---------------------------
# Initial render
# ---------------------------
render_chat()
render_sidebar()

# ---------------------------
# User input
# ---------------------------
prompt = st.chat_input("Ask about tech trends...")

if prompt:
    timestamp = datetime.now().strftime("%H:%M:%S")
    st.session_state.chat.append({"role": "user", "content": prompt, "timestamp": timestamp})
    render_chat()

    assistant_msg = {"role": "assistant", "content": "", "reasoning": {}, "timestamp": datetime.now().strftime("%H:%M:%S")}
    st.session_state.chat.append(assistant_msg)
    assistant_placeholder = st.empty()

    final_response = ""
    reasoning_steps = {}

    with st.status("Analyzing tech trends...") as status:
        for step in graph.stream({"user_input": prompt}):
            for node, value in step.items():
                start_time = datetime.now()

                # Save reasoning once
                if node not in st.session_state.reasoning_history:
                    st.session_state.reasoning_history[node] = value

                reasoning_steps[node] = value

                # Progress bar per node
                progress_label = f"Processing step: {node}"
                progress = st.progress(0, text=progress_label)

                # Stream token by token
                node_response = value.get("response", "")
                if node_response:
                    for token in node_response.split():
                        final_response += token + " "
                        assistant_placeholder.markdown(
                            f'<div class="assistant-msg">{final_response}'
                            f'<div class="timestamp">{assistant_msg["timestamp"]}</div></div>',
                            unsafe_allow_html=True
                        )
                        time.sleep(0.03)

                # Step complete
                progress.progress(100, text=f"✅ Completed: {node}")
                end_time = datetime.now()

                # Add to timeline
                st.session_state.timeline.append({"node": node, "start_time": start_time, "end_time": end_time})

                render_sidebar()

    status.update(label="✅ Analysis Complete", state="complete")

    # Save final assistant message
    assistant_msg["content"] = final_response.strip()
    assistant_msg["reasoning"] = reasoning_steps

    render_chat()
    render_sidebar()