# Agentic AI

An Agentic AI learning workspace built with Python, LangGraph, LangChain, Groq, and Jupyter notebooks.

## Project structure

- `Basic ChatBot/` — LangGraph chatbot notebook and local environment file
- `src/agentic_ai/` — Python package entry point
- `pyproject.toml` — project metadata and dependencies
- `uv.lock` — reproducible dependency lockfile

## Requirements

- Python 3.14 or newer
- A Groq API key
- VS Code with the Python and Jupyter extensions

## Setup

From the project directory:

```bash
cd "~/Desktop/ML/Agentic AI"
source .venv/bin/activate
uv sync
```

Create `.env` in the project root and add:

```text
GROQ_API_KEY=your_api_key_here
```

Never commit `.env` or API keys.

## Run the chatbot notebook

Open `Basic ChatBot/Basic ChatBot.ipynb`, select the `Agentic AI .venv` kernel, and run the cells in order.

## Project command

```bash
uv run agentic-ai
```

## Dependency management

Add a dependency:

```bash
uv add package-name
```

Remove a dependency:

```bash
uv remove package-name
```
