
import re
from pathlib import Path

from copier import run_copy


INITIALISER_ROOT = Path(__file__).resolve().parents[1]
TEMPLATES_DIR = INITIALISER_ROOT / "templates"

AVAILABLE_TEMPLATES = {
    "basic_python": "Basic Python",
    "rag": "RAG Application",
}


def create_project(
        project_name: str,
        destination: str,
        template_name: str,
) -> Path:

    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", project_name):
        raise ValueError(
            "Use lowercase letters, numbers and hyphens."
        )

    if template_name not in AVAILABLE_TEMPLATES:
        raise ValueError("Invalid project template.")

    template_path = TEMPLATES_DIR / template_name

    if not (template_path / "copier.yml").is_file():
        raise FileNotFoundError(
            f"Template configuration not found: {template_path}"
        )

    destination_path = Path(destination).expanduser().resolve()
    project_path = (destination_path / project_name).resolve()

    if project_path.is_relative_to(INITIALISER_ROOT):
        raise ValueError(
            "Projects must be created outside the initialiser repository."
        )

    if project_path.exists():
        raise FileExistsError(
            f"Project already exists: {project_path}"
        )

    run_copy(
        src_path=str(template_path),
        dst_path=str(project_path),
        data={"project_name": project_name},
    )

    return project_path
