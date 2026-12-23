# Agentic AI

This repository is a Python 3.14 workspace for learning and experimenting with LangGraph, LangChain, Groq, Tavily, Jupyter notebooks, Model Context Protocol (MCP) servers, and Retrieval-Augmented Generation (RAG) with FAISS and ChromaDB.

## Projects

- [Basic ChatBot](./Basic%20ChatBot/README.md) — LangGraph chatbot, tool-calling, ReAct, memory, streaming, and human-in-the-loop notebooks.
- [MCP Demo](./MCP%20Demo/README.md) — LangChain/Groq agent using separate Math and Weather MCP servers.
- [Traditional RAG](./Traditional%20RAG/README.md) — Two-stage RAG pipeline with multi-format document ingestion, chunking, SentenceTransformers embeddings, FAISS/ChromaDB vector stores, and Groq-powered `RAGSearch` summarization.
- [`agentic_ai` package](./src/agentic_ai/README.md) — Minimal package with the `agentic-ai` console command.

## Prerequisites

Before first-time setup, install:

- Git
- VS Code
- VS Code Python and Jupyter extensions
- [`uv`](https://docs.astral.sh/uv/) for Python and virtual-environment management
- A Groq API key
- A Tavily API key for the notebook's Tavily search tool

## Install uv

Use the standalone installer.

### Linux and macOS

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Restart the terminal after installation, or reload your shell configuration:

```bash
exec "$SHELL"
```

Verify the installation:

```bash
uv --version
```

### Windows PowerShell

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Close and reopen the terminal, then verify:

```powershell
uv --version
```

## First-time setup

### 1. Clone the repository

```bash
git clone https://github.com/DarshanHegdeP/Agentic-AI.git
cd Agentic-AI
```

The rest of these commands assume the terminal is at the repository root containing `pyproject.toml`, `uv.lock`, and `.python-version`.

### 2. Install the required Python version

The repository pins Python 3.14 in `.python-version`:

```bash
uv python install 3.14
```

`uv` can use this version when creating or synchronizing the virtual environment.

### 3. Create the virtual environment

Create `.venv` explicitly:

```bash
uv venv --python 3.14
```

A normal `uv sync` also creates `.venv` automatically if it is missing.

### 4. Activate the virtual environment

Activation is optional when using `uv run`, but it is useful for direct `python`, `pip`, and notebook commands.

#### Linux and macOS

```bash
source .venv/bin/activate
```

#### Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

#### Windows Command Prompt

```cmd
.venv\Scripts\activate.bat
```

Verify that the activated environment is the repository environment:

```bash
python --version
which python
```

On Windows PowerShell, use:

```powershell
python --version
Get-Command python
```

When activated, your prompt should include `(.venv)`.

### 5. Install and synchronize dependencies

The recommended way to install this existing project is:

```bash
uv sync
```

This uses `pyproject.toml` and `uv.lock`, creates `.venv` if necessary, and installs the locked dependencies.

To fail instead of updating an environment when the lockfile does not match the project file:

```bash
uv sync --locked
```

No manual `pip install` step is required for the normal setup.

## Import from `requirements.txt`

This repository already has `pyproject.toml` and `uv.lock`. If you are intentionally rebuilding the environment from `requirements.txt`, first back up or remove obsolete dependency declarations, then let `uv` add them to `pyproject.toml`:

```bash
uv add -r requirements.txt
```

The MCP-specific requirements file can be imported from the MCP folder:

```bash
cd 'MCP Demo'
uv add -r requirements.txt
cd ..
```

The Traditional RAG requirements file can be imported similarly:

```bash
cd 'Traditional RAG'
uv add -r requirements.txt
cd ..
```

Do not run `uv add -r requirements.txt` repeatedly in an established project unless you intend to reconcile those dependencies. After adding or changing dependencies, refresh the lockfile and environment:

```bash
uv lock
uv sync
```

For a traditional pip-style requirements installation without changing `pyproject.toml`, use:

```bash
uv pip install -r requirements.txt
```

## Environment variables

Create a `.env` file in the repository root:

```text
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

The `.env` file is ignored by Git. Do not commit API keys or secrets.

Projects may load this file automatically with `python-dotenv`. The MCP Demo requires `GROQ_API_KEY`; the Basic ChatBot notebooks require `GROQ_API_KEY` and `TAVILY_API_KEY` for web search. In Traditional RAG, `app.py` and `query.py` use local `all-MiniLM-L6-v2` embeddings with no LLM API key, while `python -m src.search` (`RAGSearch`) requires `GROQ_API_KEY`.

## Jupyter setup

Open the workspace:

```bash
code .
```

Register the environment as a Jupyter kernel:

```bash
uv run python -m ipykernel install --user --name agentic-ai --display-name "Agentic AI (.venv)"
```

In VS Code, open a notebook and select **Agentic AI (.venv)** as the kernel.

You can also launch Jupyter through the project environment:

```bash
uv run python -m jupyter lab
```

JupyterLab may require an additional package; add it with:

```bash
uv add jupyterlab
uv sync
```

## Running the projects

### Package entry point

```bash
uv run agentic-ai
```

This prints:

```text
Agentic AI project environment is ready.
```

### Basic ChatBot notebooks

Follow [Basic ChatBot/README.md](./Basic%20ChatBot/README.md) for notebook-specific instructions.

### MCP Demo

Follow [MCP Demo/README.md](./MCP%20Demo/README.md) for starting the Weather server and running the client.

### Traditional RAG

Follow [Traditional RAG/README.md](./Traditional%20RAG/README.md) for building the FAISS vector store, running similarity retrieval (`query.py`), and running full Groq-backed RAG summarization (`python -m src.search`).

## Dependency management

```bash
# Add a package
uv add package-name

# Add a package as a development dependency
uv add --dev package-name

# Remove a package
uv remove package-name

# Update the lockfile
uv lock

# Synchronize the environment from uv.lock
uv sync

# Upgrade all packages
uv sync --upgrade

# Upgrade one package
uv sync --upgrade-package package-name

# Import dependencies from a requirements file into pyproject.toml
uv add -r requirements.txt

# Install a requirements file without updating pyproject.toml
uv pip install -r requirements.txt
```

## Recreate a broken environment

If `.venv` is stale or from a moved installation:

### Linux and macOS

```bash
rm -rf .venv
uv venv --python 3.14
uv sync
```

### Windows PowerShell

```powershell
Remove-Item -Recurse -Force .venv
uv venv --python 3.14
uv sync
```

## Troubleshooting

If `uv` is not found after installation, open a new terminal and verify that `~/.local/bin` is on `PATH` on Linux/macOS.

If VS Code does not detect the environment, select **Python: Select Interpreter** and choose:

```text
/home/subzero/Desktop/ML/Agentic AI/.venv/bin/python
```

On Windows, select the corresponding `.venv\Scripts\python.exe` interpreter.
