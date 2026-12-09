from langchain_core.messages import HumanMessage

from app.graph.workflow import graph


user_input = input("You: ")


result = graph.invoke({
    "messages": [
        HumanMessage(content=user_input)
    ]
})


print("\nAssistant:", result["messages"][-1].content)
