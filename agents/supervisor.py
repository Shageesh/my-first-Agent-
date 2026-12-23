# from llm.model import llm
# from graph.state import State
# from pydantic import BaseModel
# from typing import Literal
# import re


# class SupervisorDecision(BaseModel):

#     next_agent: Literal[
#         "research",
#         "rag",
#         "tools",
#         "writer"
#     ]


# supervisor_llm = llm.with_structured_output(
#     SupervisorDecision
# )


# def supervisor(state: State):

#     question = state["messages"][-1].content
#     question_lower = question.lower()
#     has_math_expression = any(
#         re.search(r"\d", match.group(0)) and any(
#             op in match.group(0)
#             for op in ["+", "-", "*", "/", "%"]
#         )
#         for match in re.finditer(r"[-+*/().\d\s]+", question)
#     )

#     if has_math_expression or re.fullmatch(r"[\s\d+\-*/().%^?]+", question) or any(
#         word in question_lower
#         for word in ["calculate", "calculator", "weather", "temperature"]
#     ):
#         return {
#             "next_agent": "tools"
#         }

#     if any(word in question_lower for word in ["pdf", "document", "knowledge base"]):
#         return {
#             "next_agent": "rag"
#         }

#     if any(word in question_lower for word in ["current", "latest", "recent", "news", "today"]):
#         return {
#             "next_agent": "research"
#         }

#     prompt = f"""
# You are the supervisor of a multi-agent AI system.

# Choose the best agent for the user's question.

# Available agents:

# research:
# - Current information
# - Recent information
# - People
# - Companies
# - News
# - Web research
# - Facts that may have changed

# rag:
# - Questions about uploaded PDFs/documents
# - Information stored in the knowledge base

# tools:
# - Calculator
# - Weather
# - Other external tools

# writer:
# - Final answer generation
# - Use when research/retrieval is already complete

# User question:

# {question}

# Choose exactly one agent.
# """

#     decision = supervisor_llm.invoke(prompt)

#     return {
#         "next_agent": decision.next_agent
#     }
from typing import Literal

from pydantic import BaseModel, Field

from llm.model import llm
from graph.state import State


# ============================================================
# Supervisor Decision
# ============================================================

class SupervisorDecision(BaseModel):

    next_agent: Literal[
        "chatbot",
        "research",
        "rag",
        "tools",
        "writer",
    ] = Field(
        description="The next agent that should handle the request."
    )


# ============================================================
# Structured LLM
# ============================================================

supervisor_llm = llm.with_structured_output(
    SupervisorDecision
)


# ============================================================
# Supervisor
# ============================================================

def supervisor(state: State):

    question = state["messages"][-1].content

    # Gemini can sometimes return content blocks.
    if isinstance(question, list):

        question = "".join(
            block.get("text", "")
            for block in question
            if isinstance(block, dict)
        )

    prompt = f"""
You are the supervisor of a multi-agent AI system.

Your job is to understand the user's intent and select
the SINGLE best agent.

You MUST make the decision using semantic understanding.
Do NOT use keyword matching or hard-coded rules.

Available agents:

--------------------------------------------------
chatbot
--------------------------------------------------

Use chatbot for:

- Greetings
- Casual conversation
- Simple general questions
- Questions about the AI itself
- Questions that do not require tools
- Questions that do not require web research
- Questions that do not require documents

Examples:

"Hi"
"Hello"
"What is your name?"
"How are you?"
"What is Python?"

--------------------------------------------------
research
--------------------------------------------------

Use research when the user needs:

- Web search
- Current information
- Latest information
- Recent information
- News
- People
- Companies
- Online research
- Information that may have changed

Examples:

"What is the latest news about OpenAI?"
"Who is the current CEO of Microsoft?"
"What happened today in AI?"

--------------------------------------------------
rag
--------------------------------------------------

Use rag when the user needs information from:

- Uploaded PDFs
- Documents
- Knowledge base
- Vector database
- Previously ingested documents

Examples:

"Explain chapter 3 from my PDF."
"What does my uploaded document say about databases?"

--------------------------------------------------
tools
--------------------------------------------------

Use tools when the request requires:

- Calculator
- Mathematical calculations
- Weather
- Temperature
- External APIs
- Other available tools

Examples:

"What is 25 * 50?"
"What is the weather in Chennai?"
"Calculate 100 / 4."

--------------------------------------------------
writer
--------------------------------------------------

Use writer when:

- Research has already been completed
- RAG retrieval has already been completed
- Tool results have already been obtained
- The system needs to synthesize information
- The system needs to produce the final response

IMPORTANT:

You are choosing the NEXT AGENT.

Do not answer the user's question.

Return exactly one agent.

User request:

{question}
"""

    decision = supervisor_llm.invoke(prompt)

    return {
        "next_agent": decision.next_agent
    }