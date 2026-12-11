from langchain_core.messages import HumanMessage
from app.graph.workflow import graph

while True:

    user_message = input("\nYou: ")

    result = graph.invoke({
        "messages": [
            HumanMessage(content=user_message)
        ]
    })

    print("\nAssistant:", result["messages"][-1].content)
    print("Intent:", result["message_intent"])