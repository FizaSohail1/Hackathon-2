# Todo In-Memory Console Application

A simple command-line todo management application written in Python 3.13+.

## Features

- Add todos with title and optional description
- View all todos
- Update existing todos
- Delete todos
- In-memory storage (data persists while app is running)
- Clean console interface

## Requirements

- Python 3.13 or higher
- UV package manager

## Installation

1. Ensure you have Python 3.13+ installed:

```bash
python --version
```

2. Install UV if you haven't already:

```bash
pip install uv
```

3. Run the application directly with UV:

```bash
uv run python -m todo
```

Or add the package to your environment first:

```bash
uv venv
uv pip install -e .
todo
```

## Usage

The application presents a menu-driven interface:

```
========================================
         TODO APPLICATION
========================================
[1] Add Todo
[2] View All Todos
[3] Update Todo
[4] Delete Todo
[5] Exit
----------------------------------------
Enter your choice (1-5):
```

### Adding a Todo

1. Select option [1] from the main menu
2. Enter a title (1-200 characters)
3. Enter an optional description (0-1000 characters)
4. The todo is created with a unique ID

### Viewing Todos

1. Select option [2] from the main menu
2. All todos are displayed with ID, title, description, and creation timestamp
3. Press Enter to return to the main menu

### Updating a Todo

1. Select option [3] from the main menu
2. Enter the ID of the todo you want to update
3. Enter the new title (leave blank to keep current)
4. Enter the new description (leave blank to keep current)

### Deleting a Todo

1. Select option [4] from the main menu
2. Enter the ID of the todo you want to delete
3. Confirm the deletion when prompted
4. The todo is permanently removed

### Exiting

Select option [5] from the main menu to exit the application.

**Note:** All data is lost when the application exits. This is an in-memory storage system.

## Project Structure

```
hackathon-2_todo/
├── pyproject.toml
├── README.md
└── src/
    └── todo/
        ├── __init__.py
        ├── main.py
        ├── console.py
        ├── manager.py
        ├── models.py
        └── repository.py
```

## License

This project is part of Panaversity Hackathon II.
