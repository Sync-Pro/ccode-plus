from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, ToolMessage
from typing import List, Dict, Any
from ..llm.factory import create_llm
from ..config import load_config
from ..tools.filesystem import read_file, write_file, list_directory
from ..tools.terminal import run_shell_command
from ..tools.search import search_files, search_file_content
from ..utils.safety import SafeToolWrapper
from rich.console import Console

console = Console()

SYSTEM_PROMPT = """You are CCode++, an expert AI coding assistant.
You have access to the file system and shell.
Your goal is to help the user with coding tasks, debugging, and refactoring.

GUIDELINES:
1.  **Explore First**: If you don't know the file structure, use `list_directory` or `search_files`.
2.  **Read Context**: Read relevant files before making changes.
3.  **Safety**: You are running on the user's machine. Be careful with `rm` or destructive commands.
4.  **Tests**: Try to run tests to verify your fixes if possible.
5.  **Concise**: Keep your responses to the point, but explain your plan before acting if it's complex.

Current Working Directory is the root of the project.
"""

class Agent:
    def __init__(self):
        config = load_config()
        self.llm = create_llm(config.llm)
        
        # Tools setup
        raw_tools = [read_file, list_directory, search_files, search_file_content]
        
        # Dangerous tools need wrapping check
        if config.safety.confirm_writes:
            raw_tools.append(SafeToolWrapper(write_file, needs_confirmation=True))
        else:
            raw_tools.append(write_file)
            
        if config.safety.confirm_shell:
            raw_tools.append(SafeToolWrapper(run_shell_command, needs_confirmation=True))
        else:
            raw_tools.append(run_shell_command)

        self.tools = {t.name: t for t in raw_tools}
        
        # Bind tools to LLM
        tools_for_llm = []
        for t in raw_tools:
            if isinstance(t, SafeToolWrapper):
                tools_for_llm.append(t.tool)
            else:
                tools_for_llm.append(t)
                
        self.llm_with_tools = self.llm.bind_tools(tools_for_llm)

    def invoke(self, state: Dict[str, Any]):
        user_input = state["input"]
        # history contains all previous messages
        history = state.get("chat_history", [])
        
        # We start with System Prompt + History
        messages = [SystemMessage(content=SYSTEM_PROMPT)] + history
        
        # Add current user input
        current_human_msg = HumanMessage(content=user_input)
        messages.append(current_human_msg)
        
        # Track new messages generated in this turn to return them
        new_messages = [current_human_msg]
        
        # Run the loop
        final_output = ""
        
        while True:
            response = self.llm_with_tools.invoke(messages)
            messages.append(response)
            new_messages.append(response)
            
            if not response.tool_calls:
                final_output = response.content
                break
            
            # Execute tools
            console.print(f"[dim]  Agents wants to use tools: {[tc['name'] for tc in response.tool_calls]}[/dim]")
            
            for tool_call in response.tool_calls:
                tool_name = tool_call["name"]
                args = tool_call["args"]
                tool_id = tool_call["id"]
                
                tool = self.tools.get(tool_name)
                result = ""
                if tool:
                    try:
                        # Invoke tool
                        result = tool.invoke(args)
                    except Exception as e:
                        result = f"Error executing {tool_name}: {e}"
                else:
                    result = f"Error: Tool {tool_name} not found."
                
                tool_msg = ToolMessage(content=str(result), tool_call_id=tool_id)
                messages.append(tool_msg)
                new_messages.append(tool_msg)

        return {
            "output": final_output,
            "new_messages": new_messages
        }

def build_agent():
    return Agent()
