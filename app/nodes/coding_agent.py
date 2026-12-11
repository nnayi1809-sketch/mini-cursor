from app.models.tool_model import llm_with_tools


def coding_agent(state):

    messages = [
        {
            "role": "system",
            "content": """
            You are the Coding Agent of Mini Cursor.

            You can interact with project files using the available tools.

            Rules:
            1. Use scanner_tool when the user asks to scan or inspect
               the project structure.
            2. Use file_reader_tool when the user asks to read a file.
            3. Use create_file_tool when creating a new file.
            4. Use append_file_tool when adding content at the end.
            5. Use write_file_tool only when the user explicitly
               requests complete file replacement.
            6. Never use write_file_tool for ordinary additions.
            7. For this test, use workspace/sample-project as
               the project_path unless the user specifies another path.
            8. After a tool executes, explain what happened.
            """
        }
    ] + state["messages"]

    response = llm_with_tools.invoke(messages)

    return {
        "messages": [response]
    }