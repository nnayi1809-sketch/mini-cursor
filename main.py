# from langchain_core.messages import HumanMessage

# from app.graph.workflow import graph


# user_input = input("You: ")


# result = graph.invoke({
#     "messages": [
#         HumanMessage(content=user_input)
#     ]
# })


# print("\nAssistant:", result["messages"][-1].content)
from app.tools.file_reader import read_file

result = read_file(
    "workspace/sample-project",
    "main.py"
)

print("FILE:", result["file_path"])

print("\nCONTENT:")
print(result["content"])