from app.models.llm import llm

def chat_agent(state):

    messages = [
        {
            "role": "system",
            "content": "You are a friendly conversational assistant."
        }
    ] + state["messages"]

    response = llm.invoke(messages)

    return{
        "messages" : [response]
    }