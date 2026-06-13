# JavaScript Runtime with LLM Tools

## 📌 Overview
This project implements a JavaScript runtime using Python. It executes JavaScript code using the QuickJS engine and enhances functionality with AI-powered explanations using Ollama (local LLM).

---

## 🚀 Features
- Execute JavaScript code using Python
- Supports CLI modes:
  - run → executes JS code
  - explain → explains JS code using AI
  - debug → runs and helps debug code
- Uses QuickJS for JavaScript execution
- Uses Ollama (LLaMA3) for AI-based explanation and error suggestions
- Works completely offline (no API required)

---

## 🛠️ Tech Stack
- Python
- QuickJS (embedded JS engine)
- Ollama (local LLM)
- Requests library

---

##Commands used :
venv\Scripts\activate
pip install quickjs requests
ollama pull llama3
ollama serve
## Running ::
py main.py run test1.js
## Explaination ::
py main.py explain test1.js
## Debugging ::
py main.py debug test1.js
## Test for all hackathon cases ::
py main.py run test1.js
py main.py run test2.js
py main.py run test3.js
py main.py run test4.js
py main.py run test5.js