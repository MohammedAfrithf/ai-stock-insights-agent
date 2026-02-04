from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage,SystemMessage
from tools import get_stock_news,get_stock_price
from prompts import SYSTEM_PROMPT

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

agent = create_react_agent(
    model=llm,
    tools=[get_stock_price, get_stock_news],
    prompt=SYSTEM_PROMPT
    
)


def run_agent(query: str):
    result = agent.invoke({
        "messages": [HumanMessage(content=query)]
    })
    return result["messages"][-1].content
