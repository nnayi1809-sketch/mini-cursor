from langchain_core.messages import HumanMessage

from app.nodes.classifier import classify_intent

state = {
    "messages": [
        HumanMessage(content="Explain the scanner.py file")
    ]
}

result = classify_intent(state)

print(result)