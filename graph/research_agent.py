from langgraph.graph import StateGraph, START, END

from graph.state import State

from agents.research_agent import research_agent


# ============================================================
# Research Graph
# ============================================================

builder = StateGraph(State)


# ============================================================
# Research Agent
# ============================================================

builder.add_node(
    "research",
    research_agent
)


# ============================================================
# START → Research
# ============================================================

builder.add_edge(
    START,
    "research"
)


# ============================================================
# Research → END
# ============================================================

builder.add_edge(
    "research",
    END
)


# ============================================================
# Compile
# ============================================================

research_app = builder.compile()