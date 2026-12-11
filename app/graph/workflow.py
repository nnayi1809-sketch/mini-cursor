from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition

from app.graph.state import State
from app.graph.router import route_intent

from app.nodes.classifier import classify_intent
from app.nodes.chat_agent import chat_agent
from app.nodes.knowledge_agent import knowledge_agent
from app.nodes.coding_agent import coding_agent

from app.tools.tool_kit import tools


graph_builder = StateGraph(State)

# Register nodes
graph_builder.add_node("classifier", classify_intent)
graph_builder.add_node("chat_agent", chat_agent)
graph_builder.add_node("knowledge_agent", knowledge_agent)
graph_builder.add_node("coding_agent", coding_agent)
graph_builder.add_node("tools", ToolNode(tools))


# Starting point
graph_builder.add_edge(START, "classifier")


# Intent routing
graph_builder.add_conditional_edges(
    "classifier",
    route_intent,
    {
        "chat": "chat_agent",
        "knowledge": "knowledge_agent",
        "code": "coding_agent"
    }
)


# Coding Agent tool routing
graph_builder.add_conditional_edges(
    "coding_agent",
    tools_condition
)

graph_builder.add_edge("tools", "coding_agent")


# Other agents
graph_builder.add_edge("chat_agent", END)
graph_builder.add_edge("knowledge_agent", END)


# Compile
graph = graph_builder.compile()