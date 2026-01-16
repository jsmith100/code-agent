import requests
import json
from .config import OLLAMA_API, MODEL

def chat(messages, tools=None):
    """Send chat request to Ollama with optional tool support"""
    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": True
    }
    
    if tools:
        payload["tools"] = tools
    
    response = requests.post(OLLAMA_API, json=payload, stream=True)
    
    full_response = ""
    tool_calls = []
    
    for line in response.iter_lines():
        if line:
            data = json.loads(line)
            if "message" in data:
                msg = data["message"]
                content = msg.get("content", "")
                if content:
                    print(content, end="", flush=True)
                    full_response += content
                
                if "tool_calls" in msg:
                    tool_calls.extend(msg["tool_calls"])
    
    if full_response:
        print()
    
    return {"content": full_response, "tool_calls": tool_calls}
