# NoTo

**Personal Task Manager**

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![Version](https://img.shields.io/badge/Version-v1.0.0-green.svg)](https://github.com/Esfanli/NoTo)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

NoTo is a simple command-line task manager built with Python for organizing daily tasks, managing related work, and keeping useful notes in one place.

The name **NoTo** comes from **Note + Todo**.

What started as a basic Todo List evolved into a flexible CLI application where **Todos, Groups, Notes** can be organized together, including deeply nested Groups.

## Features

### Todos
- Create Todos
- Edit Todo titles
- Delete Todos
- Mark Todos as completed or incomplete
- Display completion status

### Groups
- Create Groups
- Edit Group names
- Delete Groups
- Create Todos and Notes inside Groups
- Create Groups inside other Groups
- Nest Groups to any depth
- Manage items inside nested Groups

### Notes
- Create Notes
- Edit Note titles
- Edit Note content
- Delete Notes
- Store Notes directly in the main list or inside Groups

### Other Features
- JSON-based data persistence
- Automatic saving of changes
- Automatic loading of saved data
- Input validation
- Error handling
- Simple command-line interface
- Hierarchical organization with nested Groups

## How Groups Work
Groups are flexible and are not limited to a fixed structure.

A Group can contain Todos, Notes, and other Groups. A nested Group can contain the same types of items again, allowing you to build an organization structure that fits your needs.

For example:

```text
University
├── Mathematics
│   ├── Todo: Complete homework
│   ├── Todo: Prepare for exam
│   └── Note: Important formulas
│
└── Programming
    ├── Python
    │   ├── Todo: Practice OOP
    │   ├── Todo: Build a project
    │   └── Note: Python concepts
    │
    └── C++
        ├── Todo: Review pointers
        └── Note: STL notes
```

There is no fixed nesting depth. You can create a Group inside another Group, then create another Group inside that Group, and continue organizing your workspace as needed.

## Data Persistence
NoTo stores user data in a local JSON file named:

```text
todo_data.json
```

The file is created automatically when NoTo saves data.

Todos, Groups, and Notes are saved to this file and loaded again when the application starts.

Each user can therefore keep their own local data without requiring a database or external service.

> `todo_data.json` is a runtime data file and should not be committed to the repository.

## Project Structure
```text
NoTo/
├── app/
│   ├── NoTo_app.py
│   ├── models.py
│   ├── ui.py
│   └── data.py
│
├── .gitignore
├── LICENSE
├── README.md
└── `todo_data.json`
```

### File Overview

| File | Description |
|------|-------------|
| `NoTo_app.py` | Application entry point and main program flow |
| `models.py` | Todo, Group, and Note classes |
| `ui.py` | Command-line menus and user interactions |
| `data.py` | Data loading and saving logic |
| `README.md` | Project documentation |
| `LICENSE` | Project license |
| `.gitignore` | Files excluded from Git |

## Requirements
- Python 3.x
- Windows, Linux, or macOS
- No external Python packages are required

NoTo uses Python's standard library, including `uuid` for generating unique IDs.

> NoTo has currently been tested on Windows.

## Installation
Clone the repository:

```bash
git clone https://github.com/Esfanli/NoTo.git
```

Enter the project directory:

```bash
cd NoTo
```

Run the application:

```bash
python app/NoTo_app.py
```

## Usage
When NoTo starts, the main menu provides access to the core Todo, Group, and Note functionality.

```text
===========================================================
N O T O
Personal Task Manager
___________________________________________________________

MAIN MENU

(Enter index number for choice)

0. display
1. Open Group/Note
2. Add new ToDo/Group/NoTe
3. Edit item
4. Delete item
5. Toggle todo
6. Exit

===========================================================
:>> 
```

From Groups, you can create and manage Todos, Notes, and additional nested Groups.

## Preview

![NoTo Main Menu](screenshots/main-menu.png)

## Version

**Current Version: v1.0.0**

NoTo v1.0.0 is the first official release of the project.

This version focuses on the core functionality of NoTo: Todos, Groups, nested Groups, Notes, JSON data persistence, input validation, error handling, and a clean command-line interface.

## Roadmap

Future versions of NoTo may expand its productivity and workspace capabilities.

A planned direction for **v2.0** is a **Workspace Dashboard** that can provide an overview of Todos, completed tasks, Groups, Notes, and other useful statistics.

## About the Project

NoTo was created as a practical Python project focused on building a complete command-line application while working with object-oriented programming, functions, loops, conditional logic, data structures, file handling, JSON persistence, input validation, and recursive hierarchical structures.

The project began as a simple Todo List and gradually evolved into a flexible system capable of handling both straightforward task management and deeply nested organization.

## Author

**Esfanli**
GitHub: [@Esfanli](https://github.com/Esfanli)

## License
NoTo is licensed under the MIT License.

See the [LICENSE](LICENSE) file for more information.
