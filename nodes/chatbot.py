from graph.state import State
from llm.model import llm
from llm.model import llm_with_tools


def chatbot(state: State):

    response = llm_with_tools.invoke(
    state["messages"]
)

    return {
        "messages": [response]
    }