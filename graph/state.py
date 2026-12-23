# from typing import TypedDict, Annotated

# from langchain_core.messages import BaseMessage
# from langgraph.graph.message import add_messages


# class State(TypedDict):
#     # Conversation history
#     messages: Annotated[
#         list[BaseMessage],
#         add_messages
#     ]

#     # Planner
#     next_step: str

#     # Reflection
#     review: str
#     needs_revision: bool

#     # RAG
#     documents: list[str]

#     # Optional metadata
#     sources: list[str]


from typing import TypedDict, Annotated

from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages



class State(TypedDict):

    messages: Annotated[
        list[BaseMessage],
        add_messages
    ]

    question: str

    next_agent: str

    completed_agents: list[str]

    search_results: list[str]

    documents: list[str]

    answer: str

    review: str

    needs_revision: bool