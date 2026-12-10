from pathlib import Path

def read_file(project_path : str,file_path : str) -> dict:

    root = Path(project_path).resolve()

    target = Path(root/file_path).resolve()

    if not target.is_relative_to(root):
        raise PermissionError("File outside the folder is not allowed")

    if not target.exists():
        raise FileNotFoundError("File does not exists")

    if not target.is_file():
        raise IsADirectoryError("Given path is not a file")

    with open(target, "r", encoding="utf-8") as file:
        content = file.read()


    return {
        "file_path": str(target.relative_to(root)),
        "content": content
    }