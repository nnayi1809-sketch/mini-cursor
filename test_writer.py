
from app.tools.file_writer import create_file, write_file,append_file


PROJECT_PATH = "workspace/sample-project"


# Test 1: Create a new file

result = create_file(
    PROJECT_PATH,
    "calculator.py",
    "def multiply(a, b):\n    return a * b\n"
)

print(result)


# Test 2: Read the newly created file

from app.tools.file_reader import read_file

result = read_file(
    PROJECT_PATH,
    "calculator.py"
)

print("\nFile contents:")
print(result["content"])


# Test 3: Update the file

result = write_file(
    PROJECT_PATH,
    "calculator.py",
    "def multiply(a, b):\n    return a * b\n\nprint(multiply(5, 3))",
    overwrite=True
)

print("\n", result)

append_file(
    "workspace/sample-project",
    "calculator.py",
    "\n\ndef multiply(a, b):\n    return a * b\n"
)

result = read_file(
    PROJECT_PATH,
    "calculator.py"
)

print("\nFile contents:")
print(result["content"])
