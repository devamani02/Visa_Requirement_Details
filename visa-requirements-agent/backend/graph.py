from langgraph.graph import StateGraph
from backend.agent_nodes import fetch_node, format_node

def build_graph():
    builder = StateGraph(dict)

    builder.add_node("fetch", fetch_node)
    builder.add_node("format", format_node)

    builder.set_entry_point("fetch")

    builder.add_edge("fetch", "format")

    return builder.compile()