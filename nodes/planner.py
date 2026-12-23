from graph.state import State


def planner(state: State):
    """
    Planner Node

    This node decides what should happen next.
    For now, it always sends execution to the chatbot.
    """

    return {
        "next": "chatbot"
    }
