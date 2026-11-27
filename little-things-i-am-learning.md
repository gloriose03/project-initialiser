## Python Automation

### pathlib

- A built-in Python library for working with files and directories.
- `Path()` — Represents a filesystem path.
- `mkdir()` — Creates directories.
- `exists()` — Checks whether a file or directory exists.
- `write_text()` — Creates or writes text to a file.
- `expanduser()` — Converts `~` into the user's home directory.
- `resolve()` — Resolves a path into an absolute path.

### Separation of Concerns

- Each module should have a specific responsibility.
- `main.py` coordinates the application.
- Individual modules perform specific tasks.
- Makes code easier to maintain, test and reuse.

### Python Entry Point

- `if __name__ == "__main__":` ensures that code runs when the script is executed directly, rather than when it is imported.

### Project Scaffolding

- Automatically generating the initial files and folders for a new project.

### Project Bootstrapping

- Preparing a new project for development, including its environment, dependencies and version control.


## Project Templating

### Copier

- A tool that generates projects from reusable templates.
- Asks questions and uses the answers to customise generated files.
- Supports updating generated projects when their templates evolve, when configured for updates.
- Avoids hardcoding project structures inside Python scripts.

### copier.yml

- The configuration file used by Copier.
- Defines questions, default values and available choices.

### Jinja

- A templating engine used to generate dynamic files.
- Uses placeholders such as `{{ project_name }}`.
- Replaces placeholders with actual values when generating a project.

### .jinja files

- Template files rather than final project files.
- For example, README.md.jinja becomes README.md after generation.

### Separation of templates and automation

- Templates define what a project contains.
- Automation scripts define how a project is created and configured.
- Separating them makes it easier to support different project types without duplicating automation code.

## Integrating Copier with Python

### Copier Python API

- Copier can be used directly inside Python scripts instead of running terminal commands.
- `run_copy()` generates a project from a selected template.
- `src_path` specifies the template location.
- `dst_path` specifies where the project should be generated.
- `data` allows Python to pass answers directly to Copier.

### Regular Expressions

- The `re` module is a built-in Python library for matching text patterns.
- `re.fullmatch()` checks whether an entire string matches a pattern.
- Regular expressions can be used to validate project names.

### Constants

- Constants are conventionally written using uppercase variable names.
- Examples include `INITIALISER_ROOT`, `TEMPLATES_DIR` and `AVAILABLE_TEMPLATES`.
- Centralising configuration makes the application easier to maintain.

### Input Validation

- Validate user input before performing filesystem operations.
- Prevent accidental overwriting of existing projects.
- Prevent projects from being generated inside the initialiser repository.

### Single Source of Truth

- Define information in one place and reuse it throughout the application.
- Avoid duplicating the available project types across multiple Python files.
