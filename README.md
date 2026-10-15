# 🤖 J.A.R.V.I.S. Core Engine & Cognitive RPA Swarm

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Local LLM](https://img.shields.io/badge/LLM-GGUF%20%7C%20llama--cpp-orange.svg)](https://github.com/ggerganov/llama.cpp)
[![Vision](https://img.shields.io/badge/Vision-Moondream2-purple.svg)](https://huggingface.co/vikhyatk/moondream2)
[![Vector DB](https://img.shields.io/badge/VectorDB-ChromaDB-red.svg)](https://www.trychroma.com/)
[![Privacy](https://img.shields.io/badge/Privacy-100%25%20Offline%20%26%20Local-success.svg)](#security--vault-system)

**J.A.R.V.I.S.** (*Just A Rather Very Intelligent System*) is a private, fully offline, multi-agent autonomous assistant and cognitive Robotic Process Automation (RPA) swarm. Built for local execution on personal hardware, it couples quantized local Large Language Models (LLMs), real-time visual screen perception, autonomous subconscious document crawling, semantic retrieval-augmented generation (RAG), and secure human-in-the-loop OS automation.

---

## 📑 Table of Contents
- [Key Features](#-key-features)
- [System Architecture](#-system-architecture)
- [Project Structure](#-project-structure)
- [Security & Vault System](#-security--vault-system)
- [Prerequisites & Requirements](#-prerequisites--requirements)
- [Installation & Setup](#-installation--setup)
- [Configuration](#-configuration)
- [Running J.A.R.V.I.S.](#-running-jarvis)
- [Testing](#-testing)
- [Safety & Failsafes](#-safety--failsafes)

---

## 🌟 Key Features

- **🧠 100% Local Inference**: Zero cloud API dependencies. Powered by `llama-cpp-python` with hardware GPU layer offloading for blazing-fast local GGUF model execution (e.g., Gemma 2, Llama 3).
- **👁️ "Optic Nerve" Vision Service**: Background screen perception using `vikhyatk/moondream2` running on CPU, continuously observing active software windows and readable screen content without VRAM collisions.
- **🕵️ Subconscious File Watchdog**: Background file crawler that monitors Windows user directories (`Downloads`, `Documents`, `Desktop`). Automatically detects and ingests priority academic/project documents (`.pdf`, `.docx`, `.txt`) containing trigger keywords into long-term memory.
- **📚 Local RAG Memory**: Embedded vector storage using `ChromaDB` for sharded PDF and document storage with semantic context retrieval.
- **🤝 Multi-Agent Collaboration**:
  - **Orchestrator Agent**: Context analysis, intent classification, and intelligent routing.
  - **Engineering Agent**: Formulates terminal commands, keystrokes, and keyboard macros to accomplish physical OS tasks.
- **🔒 Brokered Vault Security**: Abstracted credential broker preventing API tokens, passwords, and sensitive keys from ever entering model prompt histories.
- **🛑 Human-in-the-Loop Validation**: Strict safety gates requiring manual user confirmation (`y/n`) prior to executing shell commands, hotkeys, or automated typing.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    User([User / Operator]) -->|Command or Prompt| Main[Main Runner / Swarm Loop]

    subgraph Perception ["Perception & Background Systems"]
        Screen[Primary Monitor] -->|Screen Grab mss| Vision[Vision Service: Moondream2 CPU]
        FS[Filesystem Watcher: Downloads / Docs] -->|Trigger Match| Subconscious[Subconscious Crawler]
        Subconscious -->|Auto-Ingest| Chroma[(ChromaDB Vector Store)]
    end

    Vision -->|Visual Context| Main
    Main --> Orchestrator[Orchestrator Agent]
    Chroma <-->|Semantic Query / Context| Orchestrator

    subgraph Decision ["Routing & Execution Swarm"]
        Orchestrator -->|Direct Query| LLM[Local LLM Service: llama-cpp]
        Orchestrator -->|Terminal / Macro Task| Engineer[Engineering Agent]
        Engineer --> LLM
    end

    subgraph Security ["Security & Execution Layer"]
        Vault[(vault.json)] -.->|Safe Key Injection| VaultBroker[Vault Broker]
        Engineer --> VaultBroker
        VaultBroker --> Gate{Human Authorization Gate y/n}
        Gate -->|Approved| RPA[RPA Service: PyAutoGUI & Subprocess]
        Gate -->|Denied| Drop[Command Dropped Safely]
    end

    RPA --> HostOS[Host Operating System]
```

---

## 📂 Project Structure

```text
jarvis_v1/
├── agents/
│   ├── engineer.py           # Technical planning & RPA execution agent
│   ├── orchestrator.py       # Intent router, RAG query coordinator & vault broker
│   └── subconscious.py       # Watchdog filesystem observer & auto-ingestion
├── services/
│   ├── llm_service.py        # llama-cpp-python wrapper with GPU offload
│   ├── rag_service.py        # ChromaDB vector store & PDF/text parser
│   ├── rpa_service.py        # PyAutoGUI macro runner & safe subprocess execution
│   └── vision_service.py     # Moondream2 background vision thread
├── config.py                 # Configuration loader & directory validator
├── main.py                   # Phase 1: Smart terminal interface with manual ingestion
├── main_v2.py                # Phase 2: Autonomous cognitive RPA multi-agent swarm
├── test_mvp.py               # Unit tests for vault injection and RAG pipelines
├── requirements.txt          # Python dependencies
├── .env.example              # Environment variables template
├── vault.json.example        # Credential vault template
└── README.md                 # Project documentation
```

---

## 🔒 Security & Vault System

J.A.R.V.I.S. enforces a zero-exposure policy for credentials:

1. **Vault Placeholders**: Prompts and generated action commands use symbolic placeholders such as `{VAULT:github_token}` or `{VAULT:server_root_password}`.
2. **Execution-Time Brokering**: Raw LLM output is scanned by `OrchestratorAgent.intercept_and_broker_vault()`, which substitutes placeholders with real values from `vault.json` *only* at the boundary of execution.
3. **Repository Cleanliness**: Both `.env` and `vault.json` are excluded via `.gitignore` to prevent secret leakage.

---

## ⚙️ Prerequisites & Requirements

- **Operating System**: Windows 10/11 (or Linux with appropriate display server configurations)
- **Python**: Version `3.10` or `3.11`
- **Hardware Recommendations**:
  - **GPU**: NVIDIA GPU (6GB+ VRAM recommended for offloading GGUF layers via CUDA)
  - **RAM**: 16 GB system memory
  - **Storage**: SSD for fast model weight loading and vector search
- **Model Binaries**:
  - A GGUF quantized model (e.g. `gemma-2-2b-it-q4_k_m.gguf` or Gemma 4 / Llama 3) placed in the `models/` directory.

---

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/Surya9918/jarvis_v1.git
cd jarvis_v1
```

### 2. Create and Activate a Virtual Environment
```bash
python -m venv .venv

# On Windows (PowerShell):
.venv\Scripts\Activate.ps1

# On Windows (CMD):
.venv\Scripts\activate.bat
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

> **Note on GPU Acceleration**: For NVIDIA CUDA acceleration with `llama-cpp-python`, install with the CUDA CMake flags:
> ```bash
> pip install llama-cpp-python --upgrade --force-reinstall --no-cache-dir --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/cu121
> ```

---

## 🔧 Configuration

### 1. Environment Variables (`.env`)
Copy `.env.example` to `.env` and customize your paths:
```bash
cp .env.example .env
```

```ini
BASE_DIR=D:/JARVIS
MODEL_PATH=D:/JARVIS/models/gemma-2-2b-it-q4_k_m.gguf
VAULT_PATH=D:/JARVIS/vault.json
CHROMA_DB_DIR=D:/JARVIS/chroma_db
```

### 2. Credential Vault (`vault.json`)
Copy `vault.json.example` to `vault.json`:
```bash
cp vault.json.example vault.json
```

Fill in your personal credentials:
```json
{
  "full_name": "Your Name",
  "email": "your.email@example.com",
  "github_token": "ghp_xxxxxxxxxxxx",
  "server_root_password": "YourPasswordHere"
}
```

---

## 💻 Running J.A.R.V.I.S.

### Option A: Phase 1 Smart Terminal (`main.py`)
Interactive terminal focusing on conversational retrieval, document ingestion, and terminal command execution with safety confirmation:

```bash
python main.py
```

- **Ingest a Document**:
  ```text
  ingest D:/path/to/syllabus.pdf
  ```
- **Ask Questions / Issue Commands**:
  ```text
  Saketharam: What are the main topics in the machine learning syllabus?
  Saketharam: Clone my private repo using my github token
  ```

### Option B: Phase 2 Cognitive Swarm (`main_v2.py`)
Full multimodal multi-agent immersion with live screen analysis, background file crawlers, and automated engineering macros:

```bash
python main_v2.py
```

- **Vision-Aware Queries**: J.A.R.V.I.S. inspects your active window in real-time (e.g., *"What error is showing in my editor right now?"*).
- **Physical Macro Execution**: Commands requiring typing, hotkeys, or terminal execution are delegated to the Engineering Node with human authorization gates.

---

## 🧪 Testing

Execute the test suite to verify vault interception and RAG vector ingestion pipelines:

```bash
python -m unittest test_mvp.py
```

---

## 🛡️ Safety & Failsafes

- **PyAutoGUI Emergency Failsafe**: Slam the mouse cursor into any corner of your monitor to instantly abort any automated typing or mouse actions.
- **User Confirmation Required**: No shell command, keyboard macro, or active typing payload is sent to the OS without explicit human confirmation (`y/n`).
- **Execution Timeouts**: Shell subprocesses are bound to a strict 30-second timeout to prevent hangs.

---

## 📄 License
This project is open-source under the [MIT License](LICENSE).
