from langchain_core.tools import tool

@tool
def retrieve_docs(query: str):
    """Search the knowledge base."""
    from rag.retriever import retriever

    docs = retriever.invoke(query)

    return "\n\n".join(
        doc.page_content
        for doc in docs
    )

