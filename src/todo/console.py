"""Console user interface for the Todo application."""

from todo.manager import TodoManager


class ConsoleUI:
    """Handles all console-based user interactions."""

    def __init__(self, manager: TodoManager) -> None:
        """Initialize the console UI with a todo manager.

        Args:
            manager: The TodoManager instance.
        """
        self._manager = manager

    def run(self) -> None:
        """Start the main application loop."""
        while True:
            self._display_main_menu()
            choice = self._get_input("Enter your choice (1-5): ").strip()

            if choice == "1":
                self._handle_add()
            elif choice == "2":
                self._handle_view_all()
            elif choice == "3":
                self._handle_update()
            elif choice == "4":
                self._handle_delete()
            elif choice == "5":
                self._print("Goodbye!")
                break
            else:
                self._print_error("Invalid choice. Please enter a number from 1 to 5.")

    def _display_main_menu(self) -> None:
        """Display the main menu."""
        self._print("\n" + "=" * 40)
        self._print("         TODO APPLICATION")
        self._print("=" * 40)
        self._print("[1] Add Todo")
        self._print("[2] View All Todos")
        self._print("[3] Update Todo")
        self._print("[4] Delete Todo")
        self._print("[5] Exit")
        self._print("-" * 40)

    def _handle_add(self) -> None:
        """Handle adding a new todo."""
        self._print("\n--- Add New Todo ---")

        title = self._get_input("Enter todo title: ").strip()
        if not title:
            self._print_error("Title cannot be empty.")
            return

        if len(title) > 200:
            self._print_error("Title must be 200 characters or fewer.")
            return

        description = self._get_input("Enter description (optional): ").strip()

        if len(description) > 1000:
            self._print_error("Description must be 1000 characters or fewer.")
            return

        try:
            todo = self._manager.add_todo(title, description)
            self._print(f"\nTodo added successfully! (ID: {todo.id})")
        except ValueError as e:
            self._print_error(str(e))

    def _handle_view_all(self) -> None:
        """Handle viewing all todos."""
        self._print("\n--- All Todos ---")

        todos = self._manager.get_all_todos()

        if not todos:
            self._print("No todos found. Add some todos first.")
        else:
            for i, todo in enumerate(todos, 1):
                self._print(f"\n{i}. " + "-" * 35)
                self._print(f"ID: {todo.id}")
                self._print(f"Title: {todo.title}")
                if todo.description:
                    self._print(f"Description: {todo.description}")
                self._print(f"Created: {todo.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
                self._print("-" * 35)

        self._get_input("\nPress Enter to continue...")

    def _handle_update(self) -> None:
        """Handle updating an existing todo."""
        self._print("\n--- Update Todo ---")

        todos = self._manager.get_all_todos()
        if not todos:
            self._print("No todos found. Add some todos first.")
            return

        todo_id_input = self._get_input("Enter todo ID to update: ").strip()

        try:
            todo_id = int(todo_id_input)
        except ValueError:
            self._print_error("Invalid ID format. Please enter a numeric ID.")
            return

        todo = self._manager.get_todo_by_id(todo_id)
        if todo is None:
            self._print_error(f"Todo with ID {todo_id} not found.")
            return

        self._print("\nCurrent todo:")
        self._print(str(todo))

        self._print("\nLeave blank to keep current value.")
        new_title = self._get_input("Enter new title: ").strip()
        new_description = self._get_input("Enter new description: ").strip()

        try:
            updated_todo = self._manager.update_todo(
                todo_id,
                title=new_title if new_title else None,
                description=new_description if new_description else None,
            )
            if updated_todo:
                self._print("\nTodo updated successfully!")
        except ValueError as e:
            self._print_error(str(e))

    def _handle_delete(self) -> None:
        """Handle deleting a todo."""
        self._print("\n--- Delete Todo ---")

        todos = self._manager.get_all_todos()
        if not todos:
            self._print("No todos found. Add some todos first.")
            return

        todo_id_input = self._get_input("Enter todo ID to delete: ").strip()

        try:
            todo_id = int(todo_id_input)
        except ValueError:
            self._print_error("Invalid ID format. Please enter a numeric ID.")
            return

        todo = self._manager.get_todo_by_id(todo_id)
        if todo is None:
            self._print_error(f"Todo with ID {todo_id} not found.")
            return

        self._print("\nTodo to delete:")
        self._print(str(todo))

        confirmation = self._get_input("\nAre you sure? (y/n): ").strip().lower()

        if confirmation != "y":
            self._print("Delete cancelled.")
            return

        if self._manager.delete_todo(todo_id):
            self._print("Todo deleted successfully.")
        else:
            self._print_error("Failed to delete todo.")

    def _get_input(self, prompt: str) -> str:
        """Get user input with a prompt.

        Args:
            prompt: The prompt to display.

        Returns:
            The user's input string.
        """
        return input(prompt)

    def _print(self, message: str) -> None:
        """Print a message to the console.

        Args:
            message: The message to print.
        """
        print(message)

    def _print_error(self, message: str) -> None:
        """Print an error message to the console.

        Args:
            message: The error message to print.
        """
        self._print(f"\nError: {message}")
