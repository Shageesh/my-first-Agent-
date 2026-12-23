

from llm.model import llm
# from tools.web_search import web_search
from tools.wiki_tool import search_tool

from langgraph.prebuilt import ToolNode


# ============================================================
# Research Tools
# ============================================================

research_tools = [
    
    search_tool,
]


# ============================================================
# Research LLM
# ============================================================

research_llm = llm.bind_tools(
    research_tools
)


# ============================================================
# Research Tool Node
# ============================================================

research_tool_node = ToolNode(
    research_tools
)


# ============================================================
# Research Agent
# ============================================================

def research_agent(state):

    response = research_llm.invoke(
        state["messages"]
    )

    # --------------------------------------------------------
    # No tool call
    # --------------------------------------------------------

    if not response.tool_calls:

        return {
            "messages": [response],
            "next_agent": "writer"
        }

    # --------------------------------------------------------
    # Execute research tools
    # --------------------------------------------------------

    tool_result = research_tool_node.invoke(
        {
            "messages": [
                *state["messages"],
                response
            ]
        }
    )

    # --------------------------------------------------------
    # Return research result
    # --------------------------------------------------------

    return {
        "messages": [
            response,
            *tool_result["messages"]
        ],
        "next_agent": "writer"
    }