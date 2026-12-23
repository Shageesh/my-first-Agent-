
from langgraph.graph import StateGraph, START, END

from graph.state import State

from agents.supervisor import supervisor
from agents.research_agent import research_agent
from agents.rag_agent import rag_agent
from agents.tool_agent import tool_agent
from agents.writer_agent import writer_agent

from nodes.chatbot import chatbot

from graph.router import supervisor_router

from memory.history import memory


# ============================================================
# Main Multi-Agent Graph
# ============================================================

builder = StateGraph(State)


# ============================================================
# Add Agents
# ============================================================

builder.add_node(
    "supervisor",
    supervisor
)

builder.add_node(
    "chatbot",
    chatbot
)

builder.add_node(
    "research",
    research_agent
)

builder.add_node(
    "rag",
    rag_agent
)

builder.add_node(
    "tools",
    tool_agent
)

builder.add_node(
    "writer",
    writer_agent
)


# ============================================================
# START → Supervisor
# ============================================================

builder.add_edge(
    START,
    "supervisor"
)


# ============================================================
# Supervisor → Agent
# ============================================================

builder.add_conditional_edges(
    "supervisor",
    supervisor_router,
    {
        "chatbot": "chatbot",
        "research": "research",
        "rag": "rag",
        "tools": "tools",
        "writer": "writer",
    }
)


# ============================================================
# Chatbot → END
# ============================================================

builder.add_edge(
    "chatbot",
    END
)


# ============================================================
# Research → Writer
# ============================================================

builder.add_edge(
    "research",
    "writer"
)


# ============================================================
# RAG → Writer
# ============================================================

builder.add_edge(
    "rag",
    "writer"
)


# ============================================================
# Tools → Writer
# ============================================================

builder.add_edge(
    "tools",
    "writer"
)


# ============================================================
# Writer → END
# ============================================================

builder.add_edge(
    "writer",
    END
)


# ============================================================
# Compile
# ============================================================

app = builder.compile(
    checkpointer=memory
)