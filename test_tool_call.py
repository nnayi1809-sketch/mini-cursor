
from langchain_core.messages import HumanMessage

from app.models.tool_model import llm_with_tools


response = llm_with_tools.invoke([
    HumanMessage(
        content="""
        Scan the project directory workspace/sample-project
        and tell me which files are available.
        """
    )
])


print("LLM RESPONSE:")
print(response.content)

print("\nTOOL CALLS:")
print(response.tool_calls)
