from app.models.llm import llm
from app.tools.tool_kit import tools

llm_with_tools = llm.bind_tools(tools)

