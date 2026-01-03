from langchain_core.tools import tool
from pathlib import Path
import fnmatch
import os

@tool
def search_files(pattern: str, dir_path: str = ".", recursive: bool = True) -> str:
    """
    Searches for files matching a glob pattern (e.g., "*.py", "src/**/*.ts").
    Returns a list of matching file paths.
    """
    matches = []
    path = Path(dir_path)
    
    if not path.exists():
        return "Directory does not exist."

    try:
        # Use simple globbing
        # If recursive is True and pattern includes **, it works automatically in rglob
        # otherwise we manually walk.
        
        # Simplify: just walk and match
        for root, dirs, files in os.walk(dir_path):
            if not recursive and root != str(path):
                continue
            
            for filename in files:
                if fnmatch.fnmatch(filename, pattern):
                    matches.append(os.path.join(root, filename))
        
        if not matches:
            return "No files found matching the pattern."
        
        return "\n".join(matches[:100]) # Limit to 100
    except Exception as e:
        return f"Error searching files: {e}"

@tool
def search_file_content(query: str, dir_path: str = ".") -> str:
    """
    Searches for a string content inside files in a directory.
    Simple grep implementation.
    """
    results = []
    path = Path(dir_path)
    
    try:
        for root, dirs, files in os.walk(dir_path):
             # Skip hidden dirs
            if ".git" in root or "__pycache__" in root or "node_modules" in root:
                continue

            for filename in files:
                filepath = Path(root) / filename
                try:
                    # Skip binary files roughly
                    if filepath.suffix in ['.pyc', '.exe', '.dll', '.so']:
                        continue
                        
                    content = filepath.read_text(encoding="utf-8", errors="ignore")
                    if query in content:
                        # Find context
                        lines = content.splitlines()
                        for i, line in enumerate(lines):
                            if query in line:
                                results.append(f"{filepath}:{i+1}: {line.strip()}")
                                if len(results) > 50:
                                    break
                except:
                    continue
            if len(results) > 50:
                break
        
        if not results:
            return "No matches found."
            
        return "\n".join(results)
    except Exception as e:
        return f"Error searching content: {e}"
