from llm.model import llm


def reflection(state):

    question = state["messages"][0].content
    answer = state["messages"][-1].content

    prompt = f"""
You are an expert reviewer.

Question:
{question}

Answer:
{answer}

Review the answer.

If the answer is good,
reply ONLY:

GOOD

Otherwise reply:

BAD

Then explain why.
"""

    review = llm.invoke(prompt).content

    return {
        "review": review,
        "needs_revision": review.startswith("BAD")
    }