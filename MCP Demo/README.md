# MCP Demo

This project demonstrates a LangChain agent calling tools exposed through MCP servers.

The Python client connects to:

- A Math MCP server over `stdio`
- A Weather MCP server over streamable HTTP

The client asks Groq to solve `(3 + 5) × 12` and to report the weather in London.

## Server behavior

### Math server

`Math Server.py` exposes:

- `add(a, b)`
- `multiply(a, b)`

It communicates over the `stdio` transport.

### Weather server

`Weather.py` exposes:

- `get_weather(location)`

It starts a streamable HTTP server on the default MCP port, `8000`. The current implementation always returns:

```text
It's always raining in London
```

### Client

`client.py`:

- Loads the environment variables
- Starts the Math server through the MCP client
- Connects to `http://localhost:8000/mcp`
- Loads all discovered tools
- Uses `openai/gpt-oss-120b` through Groq
- Invokes the agent for a Math query and a Weather query

## Setup

Complete the shared setup from the [root README](../README.md):

```bash
cd '/home/subzero/Desktop/ML/Agentic AI'
uv sync
```

Create a `.env` file with:

```text
GROQ_API_KEY=your_groq_api_key
```

## Run

Start the Weather MCP server in one terminal:

```bash
cd '/home/subzero/Desktop/ML/Agentic AI/MCP Demo'
uv run python 'Weather.py'
```

In a second terminal, start the client:

```bash
cd '/home/subzero/Desktop/ML/Agentic AI/MCP Demo'
uv run python client.py
```

Run both commands from this directory because `client.py` starts `Math Server.py` using the relative filename `Math Server.py`.

## MCP dependencies

The project is covered by the root `pyproject.toml`. Its MCP-specific dependencies include:

- `langchain-groq`
- `langchain-mcp-adapters`
- `mcp`
- `langgraph`
- `python-dotenv`

The MCP folder also contains `requirements.txt` with a smaller dependency list.
