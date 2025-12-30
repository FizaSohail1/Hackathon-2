"""Main entry point for the Todo application."""

from todo.console import ConsoleUI
from todo.manager import TodoManager


def main() -> None:
    """Run the Todo application."""
    manager = TodoManager()
    ui = ConsoleUI(manager)
    ui.run()


if __name__ == "__main__":
    main()
