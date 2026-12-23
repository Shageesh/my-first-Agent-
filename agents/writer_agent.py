from llm.model import llm
from langchain_core.messages import AIMessage, HumanMessage


def _content_to_text(content):

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        return "\n".join(
            item.get("text", str(item))
            if isinstance(item, dict)
            else str(item)
            for item in content
        )

    return str(content)


def writer_agent(state):

    # ========================================================
    # Get CURRENT user question
    # ========================================================

    question = ""

    for message in reversed(state.get("messages", [])):

        if isinstance(message, HumanMessage):

            question = _content_to_text(
                message.content
            )

            break

    # ========================================================
    # Collected information
    # ========================================================

    search_results = state.get(
        "search_results",
        []
    )

    documents = state.get(
        "documents",
        []
    )

    # ========================================================
    # Conversation / Agent Results
    # ========================================================

    conversation = "\n\n".join(
        _content_to_text(message.content)
        for message in state.get("messages", [])
    )

    # ========================================================
    # Writer Prompt
    # ========================================================

    prompt = f"""
You are the final answer writer in a multi-agent AI system.

Your job is to create the final answer for the CURRENT user question.

CURRENT USER QUESTION:
{question}

RESEARCH RESULTS:
{search_results}

RETRIEVED DOCUMENTS:
{documents}

CONVERSATION AND TOOL RESULTS:
{conversation}

Instructions:

1. Answer the CURRENT user question directly.
2. Do not answer an older question.
3. Use research results when available.
4. Use retrieved documents when available.
5. Use tool results when available.
6. Do not invent information.
7. Do not mention internal agents.
8. Do not mention the supervisor.
9. Do not mention LangGraph.
10. Do not mention routing.
11. Give a clear and useful final answer.
"""

    # ========================================================
    # Generate Final Answer
    # ========================================================

    response = llm.invoke(prompt)

    final_answer = _content_to_text(
        response.content
    )

    # ========================================================
    # Return Final Answer
    # ========================================================

    return {
        "answer": final_answer,
        "messages": [
            AIMessage(
                content=final_answer
            )
        ]
    }