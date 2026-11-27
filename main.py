import subprocess

from modules.python_setup import setup_python_environment

from modules.directory_setup import (
    AVAILABLE_TEMPLATES,
    INITIALISER_ROOT,
    create_project,
)


def select_template() -> str:
    templates = list(AVAILABLE_TEMPLATES.items())

    print("\nAvailable project templates:\n")

    for index, (_, label) in enumerate(templates, start=1):
        print(f"{index}. {label}")

    while True:
        selection = input("\nSelect project type: ").strip()

        if selection.isdigit():
            index = int(selection) - 1

            if 0 <= index < len(templates):
                return templates[index][0]

        print("Invalid selection. Please try again.")


def main():
    print("\nPersonal Project Initialiser")
    print("=" * 35)

    template_name = select_template()

    project_name = input("\nProject name: ").strip()

    default_destination = str(INITIALISER_ROOT.parent)

    destination = input(
        f"Destination [{default_destination}]: "
    ).strip() or default_destination

    try:
        project_path = create_project(
            project_name=project_name,
            destination=destination,
            template_name=template_name,
        )

        print("\nProject created successfully!")
        print(f"Location: {project_path}")

        setup_python_environment(project_path)

    except (
            OSError,
            ValueError,
            RuntimeError,
            subprocess.CalledProcessError,
    ) as error:
        print(f"\nError: {error}")


if __name__ == "__main__":
    main()
