from tools.ret import retrieve_docs


def rag_agent(state):

    question = state["messages"][-1].content

    documents = retrieve_docs.invoke(
        question
    )

    return {
        "documents": documents,
        "next_agent": "writer"
    }