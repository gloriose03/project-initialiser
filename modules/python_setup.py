
import shutil
import subprocess
from pathlib import Path


def setup_python_environment(project_path: Path) -> None:

    if shutil.which("uv") is None:
        raise RuntimeError("uv is not installed or available on PATH.")

    print("\nSetting up Python environment...")

    subprocess.run(
        ["uv", "sync"],
        cwd=project_path,
        check=True,
    )

    print("\nPython environment configured successfully.")
