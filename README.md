# Code Agent

An offline AI assistant powered by Ollama with intelligent tool calling, similar to Kiro CLI.

## Features

- **Intelligent Tool Calling**: Agent automatically decides which tools to use
- **File Operations**: Read, write, search files with grep and glob
- **Bash Execution**: Run shell commands
- **AWS CLI Integration**: Manage AWS resources
- **Web Fetching**: Download content from URLs
- **Conversation History**: Persistent chat history
- **Streaming Responses**: Real-time output

## Prerequisites

- Python 3.8+
- [Ollama](https://ollama.ai) installed and running
- A model with tool support (e.g., `ollama pull llama3.2`)
- AWS CLI (optional, for AWS features)

## Installation

### From GitHub

```bash
pip install git+https://github.com/<your-username>/code-agent.git
```

### From Source

```bash
git clone https://github.com/<your-username>/code-agent.git
cd code-agent
pip install -e .
```

## Usage

Run the assistant:

```bash
code-agent
```

Just chat naturally - the agent will use tools automatically:

```
You: List all Python files in this directory
Assistant: [Uses glob_search tool automatically]

You: Read the main.py file
Assistant: [Uses read_file tool automatically]

You: What EC2 instances are running?
Assistant: [Uses aws_cli tool automatically]
```

### Commands

- `/quit` - Exit and save history
- `/clear` - Clear conversation history
- `/history` - Show message count

## Configuration

Edit `code_agent/config.py`:
- `OLLAMA_API` - Ollama endpoint
- `MODEL` - Model name
- `CONVERSATION_HISTORY_FILE` - History file location

## Available Tools

- `execute_bash` - Run shell commands
- `read_file` - Read files with optional line ranges
- `write_file` - Create/modify files
- `list_dir` - List directory contents
- `grep` - Search patterns in files
- `glob_search` - Find files by pattern
- `aws_cli` - Execute AWS CLI commands
- `web_fetch` - Fetch URL content

## License

MIT
