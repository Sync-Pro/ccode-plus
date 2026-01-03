import typer
from rich.console import Console
from rich.markdown import Markdown
from typing import List, Optional
from langchain_core.messages import HumanMessage, AIMessage

from .agent.core import build_agent

app = typer.Typer()
console = Console()

@app.command()
def main(
    prompt_parts: List[str] = typer.Argument(None, help="The instruction for the agent."),
    interactive: bool = typer.Option(True, "--interactive/--no-interactive", help="Enter interactive mode after the prompt.")
):
    """
    CCode++: The Universal Code Agent.
    """
    console.print("[bold blue]CCode++[/bold blue] initialized.", style="dim")
    
    try:
        agent_executor = build_agent()
    except Exception as e:
        console.print(f"[red]Failed to initialize agent:[/red] {e}")
        return

    chat_history = []
    
    # Initial prompt from CLI args
    initial_input = " ".join(prompt_parts) if prompt_parts else None
    
    if initial_input:
        process_turn(agent_executor, initial_input, chat_history)
        if not interactive:
            return

    # Interactive Loop
    while True:
        try:
            user_input = console.input("[bold green]>[/bold green] ")
            if not user_input.strip():
                continue
                
            if user_input.lower() in ["exit", "quit", "/bye"]:
                break
            
            process_turn(agent_executor, user_input, chat_history)
            
        except KeyboardInterrupt:
            console.print("\n[yellow]Exiting...[/yellow]")
            break
        except Exception as e:
            console.print(f"[red]Error:[/red] {e}")

def process_turn(executor, user_input, history):
    console.print(f"[dim]Thinking...[/dim]")
    
    try:
        result = executor.invoke(
            {
                "input": user_input,
                "chat_history": history
            }
        )
        
        output = result["output"]
        new_msgs = result["new_messages"]
        
        # Update history
        history.extend(new_msgs)
        
        console.print(Markdown(output))
        console.print()
    except Exception as e:
         console.print(f"[red]Agent Error:[/red] {e}")

if __name__ == "__main__":
    app()