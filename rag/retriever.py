# from rag.vectorstore import vectorstore

# retriever = vectorstore.as_retriever(
#     search_type="similarity",
#     search_kwargs={
#         "k": 3
#     }
# )

# query = "What is Deep Work?"

# docs = retriever.invoke(query)

# for i, doc in enumerate(docs, 1):
#     print("=" * 50)
#     print(f"Document {i}")
#     print("=" * 50)
#     print(doc.page_content)

try:
    # When imported by test.py or app.py
    from rag.vectorstore import vectorstore
except ImportError:
    # When running: python retriever.py
    from vectorstore import vectorstore


retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)


# if __name__ == "__main__":
#     docs = retriever.invoke("What is Deep Work?")
#     print("Number of documents:", len(docs))
#     for i, doc in enumerate(docs, 1):
#         print("=" * 50)
#         print(f"Document {i}")
#         print("=" * 50)
#         print(doc.page_content)