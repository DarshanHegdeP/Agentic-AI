# Basic ChatBot

This folder contains Jupyter notebooks demonstrating LangGraph and LangChain chatbot workflows.

## Notebooks

### `Basic ChatBot.ipynb`

Demonstrates:

- `StateGraph`, nodes, edges, and shared state
- `START` to chatbot to `END` workflows
- Groq chat model invocation and streaming
- Tavily web search
- A custom `multiply` tool
- `ToolNode` and `tools_condition`
- ReAct-style loops
- `MemorySaver` conversation memory
- `updates` and `values` streaming modes

### `Human In The Loop.ipynb`

Demonstrates:

- A human-assistance tool
- Workflow interruption with `interrupt`
- Resuming with `Command(resume=...)`
- Conversation state checkpointing with `MemorySaver`
- Resuming with the original `thread_id`

## Setup

Complete the shared setup from the [root README](../README.md):

```bash
cd '/home/subzero/Desktop/ML/Agentic AI'
uv sync
```

Create environment variables with both keys:

```text
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

The notebooks load variables using `python-dotenv`.

## Run the notebooks

Open the workspace in VS Code:

```bash
code .
```

Register the environment as a notebook kernel:

```bash
uv run python -m ipykernel install --user --name agentic-ai --display-name "Agentic AI (.venv)"
```

Select **Agentic AI (.venv)** in VS Code, open either notebook, and run the cells from top to bottom.

The notebooks use `groq:openai/gpt-oss-20b`.

## Human-in-the-loop execution

Run the request cell first. The graph pauses when it reaches the `human_assistance` tool.

Then run the resume cell. It uses `Command(resume={"data": ...})` and the same `thread_id` so the conversation continues from the interrupted checkpoint.
