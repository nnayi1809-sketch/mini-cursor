from app.models.llm import llm


def assistant_node(state):

    response = llm.invoke(state["messages"])

    return {
        "messages": [response]
    }
