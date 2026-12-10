from app.models.tool_model import llm_with_tools

def assistant_node(state):
    
    response = llm_with_tools.invoke(state["messages"])

    return {
        "messages": [response]
    }