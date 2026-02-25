# MCP Notes Manager (Groq-Powered)

A Model Context Protocol (MCP) ecosystem featuring a SQL-backed Notes Manager and a natural-language client powered by Groq.

## Features
- **MCP Server**: Python-based using `FastMCP` and `SQLite`.
- **MCP Client**: CLI-based using `Groq` to parse natural language into MCP tool calls.
- **Remote Ready**: Supports SSE transport for remote deployment (e.g., Render, Smithery).
- **SQL Backend**: Structured storage for notes with search capabilities.

## Repository Structure
- `server/`: The backend MCP server.
  - `server.py`: Main logic.
  - `Dockerfile`: Deployment configuration.
- `client/`: The CLI client.
  - `client.py`: NLI logic using Groq.
- `.env`: (Ignored) Configuration for API keys.

## Quick Start

### 1. Requirements
- Python 3.10+
- Groq API Key

### 2. Installation
```bash
# Clone the repo
git clone https://github.com/satyam969/Notes-MCP.git
cd MCP

# Create virtual environment
python -m venv venv
.\venv\Scripts\activate  # Windows
source venv/bin/activate # Linux/Mac

# Install dependencies
pip install -r server/requirements.txt
pip install -r client/requirements.txt
```

### 3. Configuration
Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your_key_here
```

### 4. Running the Client
The client will automatically launch the server in the background:
```bash
python client/client.py
```

## Local Testing (MCP Inspector)
Test the server tools in your browser:
```bash
npx @modelcontextprotocol/inspector python server/server.py
```

## Deployment
You can deploy this server to **Smithery.ai** or **Render**.
- **Smithery**: Run `npx smithery@latest init` in the root.
- **Render**: Connect your GitHub repo and use the provided `server/Dockerfile`.

## License
MIT
