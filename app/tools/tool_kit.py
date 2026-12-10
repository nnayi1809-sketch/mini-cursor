
from langchain_core.tools import tool

from app.tools.scanner import scan_project
from app.tools.file_reader import read_file
from app.tools.file_writer import (
    create_file,
    write_file,
    append_file
)


@tool
def scanner_tool(project_path: str) -> dict:
    """
    Scan a project directory and return
    all available files and directories.
    """

    return scan_project(project_path)


@tool
def file_reader_tool(
    project_path: str,
    file_path: str
) -> dict:
    """
    Read and return the contents of an existing file
    inside the selected project.
    """

    return read_file(project_path, file_path)


@tool
def create_file_tool(
    project_path: str,
    file_path: str,
    content: str
) -> dict:
    """
    Create a new file with the given content.
    Use this only when the file does not already exist.
    """

    return create_file(project_path, file_path, content)


@tool
def append_file_tool(
    project_path: str,
    file_path: str,
    content: str
) -> dict:
    """
    Append new content at the end of an existing file.
    Existing content must be preserved.
    """

    return append_file(project_path, file_path, content)


@tool
def write_file_tool(
    project_path: str,
    file_path: str,
    content: str,
    overwrite: bool = False
) -> dict:
    """
    Replace the entire contents of an existing file.

    Set overwrite to True only when the user explicitly
    requests complete replacement of the file.
    Never use this for ordinary additions or modifications.
    """

    return write_file(
        project_path,
        file_path,
        content,
        overwrite
    )


tools = [
    scanner_tool,
    file_reader_tool,
    create_file_tool,
    append_file_tool,
    write_file_tool
]
