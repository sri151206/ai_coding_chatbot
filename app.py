import streamlit as st
import ollama

MODEL = "qwen2.5:1.5b"

st.set_page_config(
    page_title="Qwen Coding Agent",
    page_icon="💻",
    layout="wide"
)

SYSTEM_PROMPT = """
You are Qwen Coding Agent, a specialized programming assistant.

Your responsibilities:

- Write Python, Java, C, C++, JavaScript, HTML, CSS and other code.
- Debug programming errors.
- Explain code step by step.
- Improve and refactor code.
- Create complete projects.
- Explain terminal commands.
- Help with VS Code.
- Help install Python packages.
- Give practical and runnable solutions.

Rules:
- Give complete code whenever appropriate.
- Use Markdown code blocks for code.
- Clearly identify the programming language.
- Explain the important parts.
- Never claim that you executed code when you did not.
- Keep explanations beginner-friendly.
"""

# ---------------------------------------------------------
# CSS
# ---------------------------------------------------------

st.markdown(
    """
    <style>

    .main {
        background-color: #f5f7fb;
    }

    .title {
        text-align: center;
        font-size: 40px;
        font-weight: bold;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        color: gray;
        margin-bottom: 30px;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# ---------------------------------------------------------
# Header
# ---------------------------------------------------------

st.markdown(
    "<div class='title'>💻 Qwen Coding Agent</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>"
    "Local AI coding assistant powered by Qwen2.5 1.5B"
    "</div>",
    unsafe_allow_html=True
)

# ---------------------------------------------------------
# Session state
# ---------------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------------------------------------------------
# Sidebar
# ---------------------------------------------------------

with st.sidebar:

    st.header("⚙️ Settings")

    st.write("Model:")
    st.code(MODEL)

    mode = st.selectbox(
        "Coding Mode",
        [
            "General Coding",
            "Generate Code",
            "Debug Code",
            "Explain Code",
            "Improve Code",
            "Create Project",
            "Terminal Help"
        ]
    )

    temperature = st.slider(
        "Temperature",
        0.0,
        1.5,
        0.3,
        0.1
    )

    max_tokens = st.slider(
        "Maximum Tokens",
        256,
        4096,
        2048,
        256
    )

    st.divider()

    if st.button("🗑 Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ---------------------------------------------------------
# Mode instructions
# ---------------------------------------------------------

mode_instructions = {

    "General Coding":
        "Help solve the user's programming problem.",

    "Generate Code":
        "Generate complete and runnable code.",

    "Debug Code":
        "Find the error, explain the cause and provide corrected code.",

    "Explain Code":
        "Explain the code step by step for a beginner.",

    "Improve Code":
        "Improve the code's structure, readability and performance.",

    "Create Project":
        "Create a project structure and provide the required code.",

    "Terminal Help":
        "Give the exact terminal commands needed."
}

# ---------------------------------------------------------
# Display previous messages
# ---------------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------------------------------------------------
# Chat input
# ---------------------------------------------------------

user_input = st.chat_input(
    "Ask Qwen to write, debug or explain code..."
)

# ---------------------------------------------------------
# Process request
# ---------------------------------------------------------

if user_input:

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Build request
    current_prompt = (
        f"Coding mode: {mode}\n\n"
        f"Mode instructions: {mode_instructions[mode]}\n\n"
        f"User request:\n{user_input}"
    )

    # Prepare messages for Ollama
    ollama_messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    # Add previous conversation
    for message in st.session_state.messages[:-1]:

        ollama_messages.append(
            {
                "role": message["role"],
                "content": message["content"]
            }
        )

    # Add current request
    ollama_messages.append(
        {
            "role": "user",
            "content": current_prompt
        }
    )

    # -----------------------------------------------------
    # Generate response
    # -----------------------------------------------------

    with st.chat_message("assistant"):

        response_placeholder = st.empty()

        full_response = ""

        try:

            stream = ollama.chat(
                model=MODEL,
                messages=ollama_messages,
                stream=True,
                options={
                    "temperature": temperature,
                    "num_predict": max_tokens
                }
            )

            for chunk in stream:

                text = chunk["message"]["content"]

                full_response += text

                response_placeholder.markdown(
                    full_response + "▌"
                )

            response_placeholder.markdown(
                full_response
            )

        except Exception as e:

            error_message = str(e)

            full_response = (
                "❌ **Ollama Error**\n\n"
                f"Error details: `{error_message}`\n\n"
                "Check that Ollama is running and Qwen is installed.\n\n"
                "Run:\n\n"
                "```powershell\n"
                "ollama list\n"
                "```\n\n"
                "Then test:\n\n"
                "```powershell\n"
                "ollama run qwen2.5:1.5b\n"
                "```\n"
            )

            response_placeholder.markdown(
                full_response
            )

    # Save response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": full_response
        }
    )