from pathlib import Path

def create_file(project_path : str,file_path : str,content : str) -> dict:

    root = Path(project_path).resolve()

    target = Path(root / file_path).resolve()

    if not target.is_relative_to(root):
        raise PermissionError("Cannot access file outside the folder")

    if target.exists():
        raise FileExistsError("File already exists")

    # Create parent directories if needed
    target.parent.mkdir(parents = True,exist_ok = True)

    # Create and write the file
    with open(target, "w", encoding="utf-8") as file:
        file.write(content)

    return {
        "status": "success",
        "message": "File created successfully",
        "file_path": str(target.relative_to(root))
    }

def write_file(project_path : str,file_path : str,content : str,overwrite : bool = False) -> dict :

    root = Path(project_path).resolve()

    target = Path(root / file_path).resolve()

    if not target.is_relative_to(root):
        raise PermissionError("Access outside project is not allowed")

    if not target.exists():
        raise FileNotFoundError("File does not exist")

    if not target.is_file():
        raise IsADirectoryError("Given path is not a file")

    #prevents accidental overwriting
    if not overwrite:
        raise PermissionError("Overwriting requires permission")

    with open(target,"w",encoding = "utf-8") as file:
        file.write(content)

    return {
        "status": "success",
        "message": "File updated successfully",
        "file_path": str(target.relative_to(root))
    }


def append_file(project_path: str, file_path: str, content: str) -> dict:

    root = Path(project_path).resolve()

    target = (root / file_path).resolve()

    if not target.is_relative_to(root):
        raise PermissionError("Access outside project is not allowed")

    if not target.exists():
        raise FileNotFoundError("File does not exist")

    if not target.is_file():
        raise IsADirectoryError("Given path is not a file")

    # Append content to existing file
    with open(target, "a", encoding="utf-8") as file:
        file.write(content)

    return {
        "status": "success",
        "message": "Content appended successfully",
        "file_path": str(target.relative_to(root))
    }
