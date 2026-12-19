# StudyDesk 2.0 — Project Specification

## Project Overview
StudyDesk 2.0 is a modular, command-line academic management application written in Python.
Its purpose is to organise subjects, tasks, study sessions, examinations and academic notes in one application.

## Objectives
- Build a maintainable multi-module Python application.
- Separate CLI presentation, business logic, validation and data persistence.
- Preserve information between application sessions using JSON.
- Provide reliable input validation and error handling.
- Make the architecture extensible without restructuring.

## Architecture

### Design principles
- Function-based architecture throughout. No classes unless a third-party library requires one.
- Strict one-way dependency flow: cli → services → repository → config.
- No circular imports. utils/ and config.py are leaf nodes that nothing in the domain imports from presentation.
- No history module or history-tracking feature.
- JSON for initial persistence. Each domain module owns one JSON file under data/.

### Layer responsibilities

| Layer | File | Responsibility |
|---|---|---|
| Entry point | main.py | Starts the application. Nothing else. |
| Configuration | config.py | DATA_DIR, JSON file paths, app-wide constants. Imports only from stdlib. |
| App lifecycle | core/application.py | Initialises data directory, launches menu loop, handles exit. |
| Main menu | core/menu.py | Renders the main menu, reads choice, dispatches to module cli.py. |
| Persistence | [module]/repository.py | load_all() and save_all(). Reads and writes JSON. No business logic. |
| Business logic | [module]/services.py | Create, update, delete, query. Calls repository. No CLI knowledge. |
| Presentation | [module]/cli.py | All user-facing input/output. Calls services. Never calls repository directly. |
| Analytics | analytics/services.py | Calls public service functions from other modules. No own repository. |
| Validation | utils/validators.py | Pure input validation functions. No domain imports. |
| Formatting | utils/formatting.py | Display formatting helpers. No domain imports. |

## Project Tree

```
StudyDesk_2.0/
├── main.py
├── config.py
├── PROJECT_SPEC.md
├── core/
│   ├── __init__.py
│   ├── application.py
│   └── menu.py
├── subjects/
│   ├── __init__.py
│   ├── repository.py
│   ├── services.py
│   └── cli.py
├── tasks/
│   ├── __init__.py
│   ├── repository.py
│   ├── services.py
│   └── cli.py
├── study/
│   ├── __init__.py
│   ├── repository.py
│   ├── services.py
│   └── cli.py
├── exams/
│   ├── __init__.py
│   ├── repository.py
│   ├── services.py
│   └── cli.py
├── notes/
│   ├── __init__.py
│   ├── repository.py
│   ├── services.py
│   └── cli.py
├── analytics/
│   ├── __init__.py
│   ├── services.py
│   └── cli.py
├── utils/
│   ├── __init__.py
│   ├── validators.py
│   └── formatting.py
├── data/
│   └── .gitkeep
└── tests/
    ├── __init__.py
    └── test_subjects.py    ← add test_[module].py only when that module is implemented
```

## Import Dependency Map

```
main.py
  └── core/application.py
        └── core/menu.py
              └── [module]/cli.py
                    └── [module]/services.py
                          └── [module]/repository.py
                                └── config.py

analytics/services.py
  └── subjects/services.py
  └── tasks/services.py
  └── study/services.py
  └── exams/services.py

utils/        — no domain imports (leaf package)
config.py     — no domain imports (leaf file)
```

## Technology
- Language: Python 3
- Interface: CLI
- Persistence: JSON (data/ directory)
- Testing: unittest (one file per module, created when that module is implemented)
- Version control: Git

## Architectural Rules
- main.py is the entry point only.
- cli.py is the only layer that performs input/output.
- services.py contains all business rules; it never imports from cli.py.
- repository.py only reads and writes JSON; it never imports from services.py.
- analytics/services.py calls other modules' services.py, not their repository.py.
- utils/ functions accept plain values; they never import from domain modules.
- config.py defines all file paths using pathlib.Path.
- Use type hints where appropriate.
- Handle invalid input and file errors gracefully.
- Do not add logger.py until logging is actively needed.
- Do not add test_[module].py until that module is implemented.

## Development Strategy
Build incrementally. Complete and test one module before starting the next.

Planned order:
1. App foundation (main.py, config.py, core/)
2. Subject Manager
3. Task Manager
4. Study Tracker
5. Exam Manager
6. Notes Manager
7. Analytics

## Core Modules
1. Dashboard (main menu)
2. Subject Manager
3. Task Manager
4. Study Tracker
5. Exam Manager
6. Notes Manager
7. Analytics

## Future Possibilities
- SQLite migration.
- Advanced analytics.
- Exporting reports.
- GUI interface.
- Backup and restore functionality.
- logger.py in utils/ when logging is needed.
