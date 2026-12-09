
from langgraph.graph import StateGraph, START, END

from app.graph.state import State
from app.nodes.assistant import assistant_node


graph_builder = StateGraph(State)


# Add node
graph_builder.add_node("assistant", assistant_node)


# Add edges
graph_builder.add_edge(START, "assistant")

graph_builder.add_edge("assistant", END)


# Compile graph
graph = graph_builder.compile()
