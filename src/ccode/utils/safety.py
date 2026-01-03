from rich.console import Console
from rich.prompt import Confirm
from langchain_core.tools import BaseTool
from functools import wraps
from typing import Any, Callable

console = Console()

def confirm_action(action_description: str) -> bool:
    """Asks the user for confirmation."""
    console.print(f"[bold yellow]⚠️  Safety Check:[/bold yellow] Agent wants to {action_description}")
    return Confirm.ask("Allow this action?")

class SafeToolWrapper:
    """Wraps a tool to add confirmation logic."""
    def __init__(self, tool: BaseTool, needs_confirmation: bool = True):
        self.tool = tool
        self.needs_confirmation = needs_confirmation
        self.name = tool.name
        self.description = tool.description
        self.args_schema = tool.args_schema
    
    def _run(self, *args, **kwargs):
        if self.needs_confirmation:
            # Construct a description of what's happening
            desc = f"run tool '{self.name}' with args: {args} {kwargs}"
            if not confirm_action(desc):
                return "Error: User denied permission to execute this tool."
        
        return self.tool._run(*args, **kwargs)
    
    # Delegate everything else
    def __getattr__(self, name):
        return getattr(self.tool, name)
    
    def invoke(self, input: Any, config: Any = None, **kwargs: Any) -> Any:
        # LangChain tools are often invoked directly
        if self.needs_confirmation:
             # Basic heuristics for description
            desc = f"run '{self.name}'"
            if isinstance(input, dict):
                desc += f" with {str(input)[:100]}..."
                
            if not confirm_action(desc):
                return "Error: User denied permission."
        return self.tool.invoke(input, config, **kwargs)
