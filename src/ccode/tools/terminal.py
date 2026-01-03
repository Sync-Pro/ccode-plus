from langchain_core.tools import tool
import subprocess
import platform

@tool
def run_shell_command(command: str) -> str:
    """Executes a shell command on the host system. Use this to run tests, git commands, or other tools."""
    # Safety checks handled by middleware
    try:
        # Use appropriate shell for OS
        use_shell = True
        
        result = subprocess.run(
            command,
            shell=use_shell,
            capture_output=True,
            text=True,
            timeout=60 # Default timeout
        )
        
        stdout = result.stdout
        stderr = result.stderr
        return_code = result.returncode
        
        output = f"Exit Code: {return_code}\n"
        if stdout:
            output += f"STDOUT:\n{stdout}\n"
        if stderr:
            output += f"STDERR:\n{stderr}\n"
            
        return output
    except subprocess.TimeoutExpired:
        return "Error: Command timed out."
    except Exception as e:
        return f"Error executing command: {str(e)}"