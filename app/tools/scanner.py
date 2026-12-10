import os
from pathlib import Path

def scan_project(project_path : str) -> dict:

    root = Path(project_path).resolve()

    if not root.exists():
        raise FileNotFoundError("Project directory does not exist")

    if not root.is_dir():
        raise NotADirectoryError("Given path is not a Directory")

    ignored_dirs = {
        ".git",
        "venv",
        ".venv",
        "__pycache__",
        "node_modules"
    }

    files = []
    directories = []

    for current_path, dir_names, file_names in os.walk(root):

        #Removing the ignored directories
        for name in dir_names[:]:
            if name in ignored_dirs:
                dir_names.remove(name)

        current = Path(current_path)

        #Store directory names
        for directory in dir_names :
            directory_path = current / directory

            directories.append(
                str(directory_path.relative_to(root))
            )

        #Store file names
        for file in file_names :
            file_path = current / file

            files.append(
                str(file_path.relative_to(root))
            )

        return {
        "root": str(root),
        "directories": sorted(directories),
        "files": sorted(files)
        }

        

