# from langchain_core.messages import HumanMessage
# from graph.builder import app


# def content_to_text(content):
#     if isinstance(content, str):
#         return content

#     if isinstance(content, list):
#         return "\n".join(
#             item.get("text", str(item))
#             if isinstance(item, dict)
#             else str(item)
#             for item in content
#         )

#     return str(content)


# config = {
#     "configurable":{
#         "thread_id":"user1"
#     }
# }


# while True:

#     question = input("You: ")

#     if question.lower()=="exit":
#         break


#     result = app.invoke(
#         {
#             "messages":[
#                 HumanMessage(
#                     content=question
#                 )
#             ]
#         },
#         config=config
#     )


#     print(
#         "Bot:",
#         result.get("answer") or content_to_text(result["messages"][-1].content)
#     )
from chat_service import ask_graph


# ============================================================
# Convert LLM content to normal text
# ============================================================

def main():
    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            continue

        answer = ask_graph(question)

        print("Bot:", answer)


if __name__ == "__main__":
    main()
