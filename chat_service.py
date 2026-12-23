from langchain_core.messages import HumanMessage

from graph.builder import app as graph_app


def content_to_text(content):
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        return "\n".join(
            item.get("text", str(item)) if isinstance(item, dict) else str(item)
            for item in content
        )

    return str(content)


def ask_graph(question: str, thread_id: str = "user1") -> str:
    config = {
        "configurable": {
            "thread_id": thread_id,
        }
    }

    result = graph_app.invoke(
        {
            "messages": [
                HumanMessage(content=question),
            ]
        },
        config=config,
    )

    answer = result.get("answer")

    if not answer:
        answer = content_to_text(result["messages"][-1].content)

    return answer
