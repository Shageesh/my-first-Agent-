from llm.model import llm
from langchain_core.messages import AIMessage


def rewrite(state):

    question = state["messages"][0].content

    answer = state["messages"][-1].content

    review = state["review"]

    prompt = f"""
Rewrite this answer.

Question:
{question}

Current Answer:
{answer}

Review:
{review}

Generate a better answer.
"""

    improved = llm.invoke(prompt)

    return {
        "messages": [
            AIMessage(content=improved.content)
        ]
    }