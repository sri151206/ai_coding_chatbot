# 💻 Qwen Local Coding Agent

A local AI-powered coding assistant built with **Python, Streamlit, Ollama, and Qwen2.5:1.5b**.

The application provides a ChatGPT-style interface for programming tasks while running the Qwen model locally on your computer. It can generate code, debug errors, explain programs, improve existing code, create project structures, and provide terminal commands.

## 🚀 Features

* 💬 Chat-based coding assistant
* 🤖 Qwen2.5:1.5b local model
* 🖥️ Streamlit web interface
* 🔒 Local AI inference
* 🔑 No Gemini/OpenAI API key required
* 🧠 Conversation memory during the current session
* 💻 Generate code
* 🐛 Debug code
* 📖 Explain code
* 🔧 Improve/refactor code
* 📁 Create project structures
* ⚡ Terminal command assistance
* 🌡️ Adjustable temperature
* 📊 Adjustable maximum response tokens
* 🗑️ Clear conversation button
* 🔄 Streaming AI responses

## 🛠️ Technologies Used

| Technology   | Purpose                 |
| ------------ | ----------------------- |
| Python       | Application programming |
| Streamlit    | Web interface           |
| Ollama       | Local LLM runtime       |
| Qwen2.5:1.5b | AI coding model         |

## 📋 Requirements

Before running the project, make sure you have:

* Python 3.10 or later
* Ollama installed
* Qwen2.5:1.5b downloaded
* VS Code or another Python IDE

## 📂 Project Structure

```text
qwen-coding-agent/
│
├── app.py
├── README.md
└── requirements.txt
```

## 📦 Installation

### 1. Clone or create the project

Create a project folder:

```powershell
mkdir qwen-coding-agent
cd qwen-coding-agent
```

Open the folder in VS Code.

### 2. Create a virtual environment

```powershell
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

If PowerShell gives an execution-policy error, you can run the application without activating the environment, or use Command Prompt instead.

### 3. Install Python packages

Create a `requirements.txt` file containing:

```text
streamlit
ollama
```

Then install them:

```powershell
pip install -r requirements.txt
```

You can also install them directly:

```powershell
pip install streamlit ollama
```

## 🤖 Configure Qwen

Check whether Ollama is installed:

```powershell
ollama --version
```

Check the installed models:

```powershell
ollama list
```

You should see:

```text
qwen2.5:1.5b
```

If the model is not installed, download it:

```powershell
ollama pull qwen2.5:1.5b
```

Test the model:

```powershell
ollama run qwen2.5:1.5b
```

If Qwen responds to your questions, the model is working correctly.

## ▶️ Run the Application

Make sure you are inside the project folder:

```powershell
cd qwen-coding-agent
```

Run Streamlit using:

```powershell
python -m streamlit run app.py
```

Using `python -m streamlit` is recommended on Windows because it avoids some issues where the `streamlit.exe` command may be blocked or unavailable.

After starting the application, Streamlit will display a local address such as:

```text
Local URL: http://localhost:8501
```

Open the address in your browser.

## 🖥️ Using the Coding Agent

After opening the application, select a coding mode from the sidebar.

### General Coding

Ask normal programming questions.

Example:

```text
What is a Python dictionary?
```

### Generate Code

Ask Qwen to create a program.

Example:

```text
Create a Python calculator using functions.
```

### Debug Code

Paste your code and error message.

Example:

```text
Why am I getting this error?

ModuleNotFoundError: No module named 'pandas'
```

### Explain Code

Paste code and ask for an explanation.

Example:

```text
Explain this Python code line by line.
```

### Improve Code

Give Qwen existing code and ask it to improve the structure or readability.

### Create Project

Ask it to generate a complete project structure.

Example:

```text
Create a Streamlit student management system with SQLite.
```

### Terminal Help

Ask for commands required to install packages, run applications, or configure projects.

Example:

```text
How do I install Flask in VS Code?
```

## ⚙️ Model Settings

The sidebar provides two model controls.

### Temperature

Controls how creative/random the responses are.

For coding, a lower value such as:

```text
0.2 - 0.5
```

is generally useful for more predictable answers.

### Maximum Tokens

Controls the maximum length of the generated response.

For larger programs, increase the value.

## 🧠 Conversation Memory

The application stores messages in Streamlit session state.

This allows Qwen to understand previous messages during the current session.

For example:

```text
User:
Create a Flask login page.

Qwen:
[creates code]

User:
Now add SQLite.

Qwen:
[updates the previous project]
```

Clicking **Clear Chat** removes the current conversation.

## 🔒 Local AI Inference

This project uses the following architecture:

```text
                User
                  │
                  ▼
          Streamlit Interface
                  │
                  ▼
             Python Code
                  │
                  ▼
               Ollama
                  │
                  ▼
          Qwen2.5:1.5b
                  │
                  ▼
          Generated Response
                  │
                  ▼
          Streamlit Interface
```

The model runs locally through Ollama.

Therefore, this application does not require:

* Gemini API key
* OpenAI API key
* Cloud AI API
* Internet connection for model inference

## ⚠️ Troubleshooting

### Problem: `ollama` command not found

Check that Ollama is installed:

```powershell
ollama --version
```

If the command is unavailable, install Ollama and restart VS Code.

### Problem: Model not found

Run:

```powershell
ollama list
```

If `qwen2.5:1.5b` is missing:

```powershell
ollama pull qwen2.5:1.5b
```

### Problem: Ollama connection error

Test:

```powershell
ollama run qwen2.5:1.5b
```

Keep Ollama running and then start Streamlit:

```powershell
python -m streamlit run app.py
```

### Problem: Streamlit command is blocked

Instead of:

```powershell
streamlit run app.py
```

use:

```powershell
python -m streamlit run app.py
```

### Problem: Python package missing

For example:

```text
ModuleNotFoundError: No module named 'ollama'
```

Run:

```powershell
pip install ollama
```

For Streamlit:

```powershell
pip install streamlit
```

## 📌 Example Prompts

You can try these prompts:

```text
Create a Python calculator.

```

```text
Debug this Python code and explain the error.

```

```text
Create a Flask REST API for a student management system.

```

```text
Explain Python classes with a simple example.

```

```text
Create a Streamlit quiz application with 10 questions.

```

```text
Convert this Python program into a Java program.

```

```text
Improve this code and make it more readable.

```

## 🔮 Future Improvements

Possible future features include:

* 📂 Upload Python/code files
* 📄 PDF/code documentation analysis
* 🧪 Run generated code
* 🔍 Automatic error detection
* 🛠️ Automatic code fixing
* 📁 Create files automatically
* 📦 Project ZIP download
* 🌐 Multiple local models
* 💾 Save conversations
* 🎨 Dark/light theme
* 🔐 Sandboxed code execution
* 🧠 RAG-based documentation search

## 📄 License

This project is intended for educational and development purposes.

You are free to modify and extend the project for your own learning and applications.

## 👨‍💻 Project Summary

**Project Name:** Qwen Local Coding Agent

**Model:** Qwen2.5:1.5b

**Inference Engine:** Ollama

**Interface:** Streamlit

**Programming Language:** Python

**Purpose:** Local AI-powered coding assistance
