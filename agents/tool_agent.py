from nodes.tool_node import tool_node
from llm.model import llm_with_tools


def tool_agent(state):

    response = llm_with_tools.invoke(
        state["messages"]
    )

    # LLM did not request a tool
    if not response.tool_calls:
        return {
            "messages": [response],
            "next_agent": "writer"
        }

    # Execute requested tool
    result = tool_node.invoke(
        {
            "messages": [
                *state["messages"],
                response
            ]
        }
    )

    return {
        "messages": [
            response,
            *result["messages"]
        ],
        "next_agent": "writer"
    }