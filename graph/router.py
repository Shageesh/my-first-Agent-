# ============================================================
# Supervisor Router
# ============================================================

def supervisor_router(state):

    next_agent = state.get("next_agent")

    if next_agent == "chatbot":
        return "chatbot"

    if next_agent == "research":
        return "research"

    if next_agent == "rag":
        return "rag"

    if next_agent == "tools":
        return "tools"

    if next_agent == "writer":
        return "writer"

    # Safe fallback
    return "chatbot"