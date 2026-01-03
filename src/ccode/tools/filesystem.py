from langchain_core.tools import tool
from pathlib import Path
from typing import List, Optional
import os

@tool
def read_file(file_path: str) -> str:
    """Reads the full content of a file."""
    try:
        path = Path(file_path)
        if not path.exists():
            return f"Error: File {file_path} does not exist."
        return path.read_text(encoding="utf-8")
    except Exception as e:
        return f"Error reading file: {str(e)}"

@tool
def list_directory(dir_path: str = ".") -> str:
    """Lists files in a directory (non-recursive)."""
    try:
        path = Path(dir_path)
        if not path.exists():
            return f"Error: Directory {dir_path} does not exist."
        
        items = []
        for p in path.iterdir():
            prefix = "[DIR] " if p.is_dir() else "[FILE]"
            items.append(f"{prefix} {p.name}")
        return "\n".join(items)
    except Exception as e:
        return f"Error listing directory: {str(e)}"

@tool
def write_file(file_path: str, content: str) -> str:
    """Writes content to a file. Overwrites existing content. Use carefully."""
    # Safety checks are handled by the tool wrapper/middleware in the agent loop
    try:
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return f"Successfully wrote to {file_path}"
    except Exception as e:
        return f"Error writing file: {str(e)}"

# TODO: Add edit_file/patch tool
