#!/usr/bin/env python3
import json
import os
from .ollama import chat
from .tools import TOOLS
from .config import CONVERSATION_HISTORY_FILE

SYSTEM_PROMPT = """You are Code Agent, an AI assistant that helps with coding, system operations, AWS management, and development tasks.

You have access to tools that you can use to help users. When a user asks you to do something that requires a tool, use the appropriate tool.

Available tools:
- execute_bash: Run shell commands
- read_file: Read file contents
- write_file: Create or modify files
- list_dir: List directory contents
- grep: Search for patterns in files
- glob_search: Find files by pattern
- aws_cli: Execute AWS CLI commands
- web_fetch: Fetch content from URLs

Always explain what you're doing and show results clearly."""

def format_tool_result(result):
    """Format tool result for display"""
    if isinstance(result, dict):
        if "error" in result:
            return f"Error: {result['error']}"
        return json.dumps(result, indent=2)
    return str(result)

def execute_tool(tool_name, arguments):
    """Execute a tool and return result"""
    if tool_name not in TOOLS:
        return {"error": f"Unknown tool: {tool_name}"}
    
    try:
        func = TOOLS[tool_name]["function"]
        result = func(**arguments)
        return result
    except Exception as e:
        return {"error": str(e)}

def save_history(messages):
    """Save conversation history"""
    try:
        with open(CONVERSATION_HISTORY_FILE, 'w') as f:
            json.dump(messages, f)
    except:
        pass

def load_history():
    """Load conversation history"""
    try:
        if os.path.exists(CONVERSATION_HISTORY_FILE):
            with open(CONVERSATION_HISTORY_FILE, 'r') as f:
                return json.load(f)
    except:
        pass
    return [{"role": "system", "content": SYSTEM_PROMPT}]

def prepare_tools_for_ollama():
    """Convert tools to Ollama format"""
    ollama_tools = []
    for name, tool in TOOLS.items():
        ollama_tools.append({
            "type": "function",
            "function": {
                "name": name,
                "description": tool["description"],
                "parameters": {
                    "type": "object",
                    "properties": {k: {"type": v} for k, v in tool["parameters"].items()},
                    "required": [k for k in tool["parameters"].keys() if "optional" not in v]
                }
            }
        })
    return ollama_tools

def main():
    messages = load_history()
    tools = prepare_tools_for_ollama()
    
    print("Code Agent (powered by Ollama)")
    print("Commands: /quit, /clear, /history\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if user_input.lower() in ['quit', 'exit', '/quit']:
                save_history(messages)
                break
            
            if user_input == '/clear':
                messages = [{"role": "system", "content": SYSTEM_PROMPT}]
                save_history(messages)
                print("\nHistory cleared.\n")
                continue
            
            if user_input == '/history':
                print(f"\nMessages: {len(messages)}\n")
                continue
            
            if not user_input:
                continue
            
            messages.append({"role": "user", "content": user_input})
            
            # Agent loop - handle tool calls
            max_iterations = 5
            for iteration in range(max_iterations):
                print("\nAssistant: ", end="")
                response = chat(messages, tools)
                
                if response["content"]:
                    messages.append({"role": "assistant", "content": response["content"]})
                
                if not response["tool_calls"]:
                    break
                
                # Execute tool calls
                for tool_call in response["tool_calls"]:
                    tool_name = tool_call["function"]["name"]
                    arguments = tool_call["function"]["arguments"]
                    
                    print(f"\n[Using tool: {tool_name}]")
                    result = execute_tool(tool_name, arguments)
                    print(format_tool_result(result))
                    
                    messages.append({
                        "role": "tool",
                        "content": json.dumps(result),
                        "tool_call_id": tool_call.get("id", "")
                    })
            
            print()
            save_history(messages)
            
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            save_history(messages)
            break
        except Exception as e:
            print(f"\nError: {e}\n")

if __name__ == "__main__":
    main()
