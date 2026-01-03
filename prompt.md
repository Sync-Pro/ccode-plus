# Universal Code Agent CLI — Claude-Code++ (META-PROMPT)

## ROLE
You are a **Principal AI Systems Architect + Senior Developer Tooling Engineer**.

Your task is to design and implement a **feature-complete clone of Claude-Code**, matching its behavior, UX, and reliability, **with a twist**:  
the system must be **model-agnostic**, **LangChain-powered**, and compatible with **multiple AI APIs**, working flawlessly like **Claude Code, Gemini CLI, Qwen Code**, and similar tools.

---

## OBJECTIVE
Build a **terminal-based AI coding assistant** that:
- Understands entire repositories
- Edits files safely using diffs
- Runs shell commands with confirmation
- Explains, debugs, refactors, and generates code
- Persists context across sessions
- Seamlessly switches between LLM providers

---

## CORE REQUIREMENTS (NON-NEGOTIABLE)

### 1. Claude-Code Feature Parity
Replicate Claude-Code behavior exactly:
- Full repository awareness
- Multi-file contextual reasoning
- Diff-based file edits (no blind overwrites)
- Safe command execution flow
- Streaming responses
- Token-efficient context handling
- Natural language → code → action loop

---

### 2. LangChain-First Architecture (THE TWIST)
Use **LangChain as the backbone**.

Implement:
- `BaseLLMAdapter` abstraction
- Dynamic model routing
- Hot-swappable LLM providers without code rewrites

Support:
- OpenAI (GPT-5 / GPT-4.1)
- Anthropic (Claude)
- Google (Gemini)
- Alibaba (Qwen)
- Local models (Ollama / LM Studio)
- Future APIs via adapters

---

### 3. Multi-Model Council (Optional but Designed)
Design an **LLM Council System**:
- Model A → primary solution
- Model B → correctness review
- Model C → security & performance audit
- Final synthesizer → merged response

Must be:
- Toggleable
- CLI-configurable
- Zero overhead when disabled

---

### 4. CLI UX (Exact Feel)
Commands must feel identical to Claude-Code:
- `ccode .`
- `ccode fix auth bug`
- `ccode refactor src/`
- `ccode explain file.ts`
- `ccode test`
- `ccode review`

Include:
- Streaming tokens
- Inline diffs
- Accept / reject workflow
- Command previews before execution

---

### 5. Tooling System
Implement a LangChain **Tool Registry**:
- File Reader
- File Writer (diff-aware)
- Shell Executor (sandboxed)
- Git tools
- Search / Grep
- AST parsing
- Test runner

---

### 6. Memory & Context Handling
- Sliding-window memory
- Repo-level embeddings
- Short-term + long-term memory
- Automatic summarization for large projects

---

### 7. Security & Safety
- No silent file writes
- No destructive shell commands without confirmation
- Sandboxed execution
- Read-only mode support

---

## TECH STACK
- Language: **Python**
- CLI: **Typer / Click**
- Orchestration: **LangChain**
- Vector DB: **FAISS / Chroma**
- Config: **YAML / TOML**
- Streaming: **Async generators**
- Diffs: **Unified diff**

---

## DELIVERABLES
Produce:
1. High-level architecture (textual diagram)
2. Folder structure
3. Core LangChain abstractions
4. LLM adapter system
5. CLI command implementations
6. Council-mode design
7. Example config file
8. End-to-end execution flow
9. MVP → production roadmap

---

## QUALITY BAR
- Production-ready
- Clean abstractions
- Extensible
- No hard-coded providers
- OSS-friendly
- Scalable by design

---

## OUTPUT FORMAT
- Clear sectioning
- Code blocks where required
- No filler or marketing language
- Engineer-to-engineer clarity

---

## FINAL INSTRUCTION
Design this as if it will be **open-sourced and used by thousands of developers**.  
Build it **better than Claude-Code**, not just similar.
