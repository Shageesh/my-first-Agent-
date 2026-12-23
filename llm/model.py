from langchain_ollama import ChatOllama

from tools.calculator import calculator
from tools.weather import weather
from tools.wiki_tool import search_tool


# ============================================================
# Base LLM
# ============================================================

llm = ChatOllama(
    model="qwen3:4b",
    temperature=0
)


# ============================================================
# Tool Agent LLM
# ============================================================

tool_tools = [
    calculator,
    weather,
]

llm_with_tools = llm.bind_tools(
    tool_tools
)


# ============================================================
# Research Agent LLM
# ============================================================

research_tools = [
    search_tool,
]

llm_with_research_tools = llm.bind_tools(
    research_tools
)