from app.models.llm import llm

def knowledge_agent(state):

    messages = [
        {
            "role": "system",
            "content": """
            You are a code understanding assistant.
            Help users understand their project and explain code clearly.
            """
        }
    ] + state["messages"]

    response = llm.invoke(messages)

    return {
        "messages": [response]
    }