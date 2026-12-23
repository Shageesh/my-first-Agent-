from langgraph.prebuilt import ToolNode
from tools.weather import weather
from tools.calculator import calculator
from tools.wiki_tool import search_tool
from tools.ret import  retrieve_docs
tool_node = ToolNode([
    calculator,
    search_tool,
    weather,
     retrieve_docs
])