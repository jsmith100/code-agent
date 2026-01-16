import subprocess
import os
import glob as glob_module
import re
import json
import requests

def execute_bash(command, timeout=30):
    """Execute bash command and return output"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=timeout)
        return {"exit_code": result.returncode, "stdout": result.stdout, "stderr": result.stderr}
    except Exception as e:
        return {"error": str(e)}

def read_file(path, start_line=None, end_line=None):
    """Read file contents with optional line range"""
    try:
        with open(path, 'r') as f:
            lines = f.readlines()
        if start_line or end_line:
            start = (start_line or 1) - 1
            end = end_line if end_line else len(lines)
            lines = lines[start:end]
        return {"content": "".join(lines), "total_lines": len(lines)}
    except Exception as e:
        return {"error": str(e)}

def write_file(path, content):
    """Write content to file"""
    try:
        os.makedirs(os.path.dirname(path) if os.path.dirname(path) else ".", exist_ok=True)
        with open(path, 'w') as f:
            f.write(content)
        return {"success": True, "path": path}
    except Exception as e:
        return {"error": str(e)}

def list_dir(path=".", recursive=False):
    """List directory contents"""
    try:
        if recursive:
            items = []
            for root, dirs, files in os.walk(path):
                for f in files:
                    items.append(os.path.join(root, f))
        else:
            items = [os.path.join(path, i) for i in os.listdir(path)]
        return {"items": items, "count": len(items)}
    except Exception as e:
        return {"error": str(e)}

def grep(pattern, path=".", file_pattern="*", max_results=100):
    """Search for pattern in files"""
    try:
        results = []
        files = glob_module.glob(f"{path}/**/{file_pattern}", recursive=True)
        regex = re.compile(pattern, re.IGNORECASE)
        
        for file in files[:max_results]:
            if os.path.isfile(file):
                try:
                    with open(file, 'r') as f:
                        for i, line in enumerate(f, 1):
                            if regex.search(line):
                                results.append({"file": file, "line": i, "content": line.strip()})
                                if len(results) >= max_results:
                                    break
                except:
                    continue
        return {"results": results, "count": len(results)}
    except Exception as e:
        return {"error": str(e)}

def glob_search(pattern, path="."):
    """Find files matching glob pattern"""
    try:
        matches = glob_module.glob(f"{path}/**/{pattern}", recursive=True)
        return {"matches": matches, "count": len(matches)}
    except Exception as e:
        return {"error": str(e)}

def aws_cli(service, operation, parameters=None):
    """Execute AWS CLI command"""
    try:
        cmd = f"aws {service} {operation}"
        if parameters:
            for key, value in parameters.items():
                cmd += f" --{key} {value}"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        return {"exit_code": result.returncode, "output": result.stdout, "error": result.stderr}
    except Exception as e:
        return {"error": str(e)}

def web_search(query):
    """Search the web (placeholder - requires API key)"""
    return {"error": "Web search requires API integration"}

def web_fetch(url):
    """Fetch content from URL"""
    try:
        response = requests.get(url, timeout=10)
        return {"status": response.status_code, "content": response.text[:5000]}
    except Exception as e:
        return {"error": str(e)}

TOOLS = {
    "execute_bash": {
        "function": execute_bash,
        "description": "Execute a bash command",
        "parameters": {"command": "string", "timeout": "int (optional)"}
    },
    "read_file": {
        "function": read_file,
        "description": "Read file contents",
        "parameters": {"path": "string", "start_line": "int (optional)", "end_line": "int (optional)"}
    },
    "write_file": {
        "function": write_file,
        "description": "Write content to a file",
        "parameters": {"path": "string", "content": "string"}
    },
    "list_dir": {
        "function": list_dir,
        "description": "List directory contents",
        "parameters": {"path": "string (optional)", "recursive": "bool (optional)"}
    },
    "grep": {
        "function": grep,
        "description": "Search for pattern in files",
        "parameters": {"pattern": "string", "path": "string (optional)", "file_pattern": "string (optional)"}
    },
    "glob_search": {
        "function": glob_search,
        "description": "Find files matching glob pattern",
        "parameters": {"pattern": "string", "path": "string (optional)"}
    },
    "aws_cli": {
        "function": aws_cli,
        "description": "Execute AWS CLI command",
        "parameters": {"service": "string", "operation": "string", "parameters": "dict (optional)"}
    },
    "web_fetch": {
        "function": web_fetch,
        "description": "Fetch content from URL",
        "parameters": {"url": "string"}
    }
}
