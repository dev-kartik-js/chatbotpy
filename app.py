import os

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

from personas import PERSONAS

# ----------------------------------------------------
# Load Environment Variables
# ----------------------------------------------------
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

# ----------------------------------------------------
# Page Config
# ----------------------------------------------------
st.set_page_config(
    page_title="AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# ----------------------------------------------------
# Title
# ----------------------------------------------------
st.title("🤖 My First AI Assistant")
st.write("Module 3 • Step 4 - AI Personas")
st.write("In this step, we'll replace the manual System Prompt with predefined AI Personas.")

st.divider()

# ----------------------------------------------------
# API Key Validation
# ----------------------------------------------------
if not api_key:
    st.error("OPENAI_API_KEY not found.")
    st.info("Create a .env file and add your API key.")
    st.stop()

# ----------------------------------------------------
# Create OpenAI Client
# ----------------------------------------------------
client = OpenAI(api_key=api_key)

# ----------------------------------------------------
# Sidebar
# ----------------------------------------------------
st.sidebar.title("Settings")

model = st.sidebar.selectbox(
    "Select Model",
    [
        "gpt-4.1-mini",
        "gpt-4.1"
    ]
)

selected_persona = st.sidebar.selectbox(
    "Choose Persona",
    list(PERSONAS.keys())
)

temperature = st.sidebar.slider(
    "Temperature",
    min_value=0.0,
    max_value=2.0,
    value=0.7,
    step=0.1
)

st.sidebar.info(f"""
### Current Temperature: **{temperature}**

| Range | Typical Use |
|-------|-------------|
| 0.0 - 0.3 | Factual, deterministic |
| 0.4 - 0.8 | General-purpose chat |
| 0.9 - 1.3 | Brainstorming |
| 1.4 - 2.0 | Creative writing |
""")


# Get the selected system prompt
system_prompt = PERSONAS[selected_persona]


# ----------------------------------------------------
# Initialize Chat Memory
# ----------------------------------------------------
if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    st.session_state.current_persona = selected_persona

# ----------------------------------------------------
# Reset Memory if Persona Changes
# ----------------------------------------------------
if selected_persona != st.session_state.current_persona:

    st.session_state.current_persona = selected_persona

    st.session_state.messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

# ----------------------------------------------------
# Clear Memory
# ----------------------------------------------------
if st.sidebar.button("🗑 Clear Memory"):

    st.session_state.messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    st.rerun()


# ----------------------------------------------------
# User Input
# ----------------------------------------------------
user_question = st.text_area(
    "Ask anything",
    height=150,
    placeholder="Example: Explain Machine Learning in simple terms."
)



# ----------------------------------------------------
# Generate Response
# ----------------------------------------------------
if st.button("Generate Response", use_container_width=True):

    if user_question.strip() == "":
        st.warning("Please enter a question.")
        st.stop()

    # Save User Message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_question
        }
    )

    st.write("### Messages Sent to the LLM")

    st.code(
        st.session_state.messages,
        language="python"
    )

    with st.spinner("Thinking..."):

        try:

            response = client.chat.completions.create(
                model=model,
                temperature=temperature,
                messages=st.session_state.messages
            )

            answer = response.choices[0].message.content

            # Save Assistant Response
            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

            st.success("Response Generated")

            st.write("### AI Response")

            st.info(answer)

        except Exception as e:

            st.error(f"Error: {e}")

st.divider()

st.caption("Module 3 • Step 6 • Chat Memory")