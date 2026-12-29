
import json
from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.prompt import Prompt

from core.assistant import ask_ai

console = Console()

BASE_DIR = Path(__file__).resolve().parent
HISTORY_FILE = BASE_DIR / "memory" / "history.json"


def load_history():
    if HISTORY_FILE.exists():
        try:
            return json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return []

    return []


def save_history(history):
    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)
    HISTORY_FILE.write_text(
        json.dumps(history, ensure_ascii=False, indent=4),
        encoding="utf-8"
    )


def main():
    history = load_history()

    console.clear()

    console.print(
        Panel(
            "[bold red]KEYEXECUTION AI[/bold red]\n"
            "[white]Artificial Intelligence Terminal[/white]\n"
            "[dim]Powered by OpenAI API[/dim]",
            border_style="red"
        )
    )

    console.print("[green]Sistema inicializado.[/green]")
    console.print("[dim]Digite /exit para sair.[/dim]\n")

    while True:
        question = Prompt.ask("[bold red]KeyExecution[/bold red]")

        if question.lower() in ["/exit", "/quit"]:
            save_history(history)
            console.print("[red]Encerrando sistema...[/red]")
            break

        if question.lower() == "/clear":
            history.clear()
            save_history(history)
            console.print("[yellow]Histórico limpo.[/yellow]")
            continue

        if not question.strip():
            continue

        try:
            with console.status("[red]Processando solicitação...[/red]"):
                answer = ask_ai(question, history)

            console.print(
                Panel(
                    Markdown(answer),
                    title="[bold red]Kx AI[/bold red]",
                    border_style="red"
                )
            )

            save_history(history)

        except Exception as error:
            console.print(f"[bold red]Erro:[/bold red] {error}")


if __name__ == "__main__":
    main()
