# CCode++ (Universal Code Agent)

**CCode++** is a powerful, terminal-based AI coding assistant designed to act as a model-agnostic alternative to tools like Claude Code. Built on top of **LangChain**, it allows you to bring your own LLM (OpenAI, Anthropic, Google Gemini, or local models via Ollama) to work on your codebase.

It features full file system access, diff-based file editing, safe shell command execution, and a beautiful streaming CLI interface.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.10+-blue.svg)

## 🌟 Key Features

*   **🤖 Model Agnostic**: Switch seamlessly between providers.
    *   **OpenAI** (GPT-4o, o1)
    *   **Anthropic** (Claude 3.5 Sonnet)
    *   **Google** (Gemini 1.5 Pro)
    *   **Ollama** (Llama 3, DeepSeek Coder, etc.)
*   **🛡️ Safety First**:
    *   **Human-in-the-Loop**: Intercepts and asks for confirmation before any file write or shell execution.
    *   **Sandboxed Shell**: executes commands safely within the user's context.
*   **🧠 Context Aware**:
    *   Intelligent file reading and searching (grep/glob).
    *   Maintains conversation history and context across the session.
*   **💻 Developer UX**:
    *   Rich terminal UI with markdown rendering and streaming responses.
    *   Inline diffs for code changes.

## 🚀 Installation

### 1. Prerequisites
- **Python 3.10+**: Ensure you have a modern Python version installed.
- **Git**: To clone the repository.

### 2. Setup & Virtual Environment

It is highly recommended to use a virtual environment to avoid dependency conflicts.

```bash
# Clone the repository
git clone https://github.com/yourusername/ccode-plus.git
cd ccode-plus

# Create a virtual environment
python -m venv venv

# Activate it:
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

You can choose between `pip` or `poetry`.

**Using pip:**
```bash
pip install -r requirements.txt
```

**Using Poetry:**
```bash
pip install poetry
poetry install
```

### 4. Configure API Keys

CCode++ needs access to an LLM. You can configure this in two ways:

#### Option A: Environment Variables (Recommended)
Add your API keys to your shell profile (`.bashrc`, `.zshrc`) or a `.env` file in the project root:
```bash
# .env file
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
GOOGLE_API_KEY=AIza...
```

#### Option B: `config.yaml`
Edit the `config.yaml` file directly for quick configuration:
```yaml
llm:
  provider: "openai"       # openai | anthropic | google | ollama
  model_name: "gpt-4o"
  api_key: "your-key-here" # (Not recommended for public repos)
```

### 5. Global Accessibility (Optional)

To run `ccode` from anywhere in your terminal:

**Windows (PowerShell):**
Add the project directory to your User PATH or create an alias in your profile:
```powershell
# Add to $PROFILE
function ccode { & "C:\path\to\ccode-plus\ccode.bat" $args }
```

**macOS/Linux:**
Create a symbolic link in `/usr/local/bin`:
```bash
ln -s /path/to/ccode-plus/ccode.sh /usr/local/bin/ccode
```
*(Note: You may need to create a simple `ccode.sh` wrapper similar to the `.bat` file for Linux).*


## 🕹️ Usage

### Interactive Mode (REPL)
Start a persistent session where the agent maintains context.
```bash
# Via Poetry
poetry run ccode

# Via Bat script (Windows)
.\ccode.bat

# Direct Python
python -m ccode.main
```

### One-Shot Command
Execute a single task and exit.
```bash
poetry run ccode "Analyze the src/ folder and write a summary in SUMMARY.md"
```

### Example Commands
*   "Fix the bug in `auth.py` where the token is not parsing correctly."
*   "Run the tests and fix any failures."
*   "Refactor `utils.py` to use Type Hints."
*   "Search for all TODOs in the codebase and list them."

## 🏗️ Architecture

CCode++ is built with a modular design:

*   **Agent Core (`src/ccode/agent`):** Uses LangChain's Tool Calling Agent to reason and act.
*   **LLM Factory (`src/ccode/llm`):** Standardizes different providers into a single `BaseChatModel` interface.
*   **Tool Registry (`src/ccode/tools`):**
    *   `filesystem.py`: Safe Read/Write operations.
    *   `terminal.py`: Shell execution.
    *   `search.py`: File globbing and content searching.
*   **Safety Layer (`src/ccode/utils`):** Wraps sensitive tools to enforce user confirmation.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1.  Fork the repository.
2.  Create your feature branch (`git checkout -b feature/AmazingFeature`).
3.  Commit your changes (`git commit -m 'Add some AmazingFeature'`).
4.  Push to the branch (`git push origin feature/AmazingFeature`).
5.  Open a Pull Request.

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.