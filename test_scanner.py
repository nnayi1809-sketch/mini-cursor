
from app.tools.scanner import scan_project


result = scan_project("workspace/sample-project")


print("PROJECT ROOT:")
print(result["root"])

print("\nDIRECTORIES:")
for directory in result["directories"]:
    print(directory)

print("\nFILES:")
for file in result["files"]:
    print(file)
