
## Project Architecture

The Project Initialiser separates project templates from automation logic, making it easier to maintain, extend and support different project types.

```mermaid
flowchart TD
    A["main.py<br/>Collect user preferences"]
    B["directory_setup.py<br/>Validate destination and invoke Copier"]
    C["Copier<br/>Process the selected template"]
    D["Basic Python Template"]
    E["RAG Template"]
    F["Generated Project<br/>Outside the initialiser repository"]

    A --> B
    B --> C
    C --> D
    C --> E
    D --> F
    E --> F
```

### Component Responsibilities

| Component | Responsibility |
|---|---|
| `main.py` | Collects user preferences and coordinates the project creation process. |
| `directory_setup.py` | Validates the project name and destination and invokes Copier. |
| Copier | Generates project files using the selected template. |
| `templates/` | Stores reusable project structures and configurations. |
| Generated project | An independent project created outside the initialiser repository. |

### Design Principles

- Separation of concerns.
- Reusable automation modules.
- Independent project templates.
- Prevention of accidental project overwrites.
- Incremental development and extensibility.
- Consistent project setup across different project types.
