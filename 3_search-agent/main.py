import os
from typing import List

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from pydantic import BaseModel, Field
from tavily import TavilyClient


class Source(BaseModel):
    """Schema for a source used by the agent"""

    url: str = Field(description="The URL of the source")


load_dotenv()
tavily = TavilyClient()


def check_api_key() -> None:
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        raise ValueError("API KEY is not set")


@tool
def search(query: str) -> str:
    """Search the web for current information, facts, news, or general topics.

    Use this tool when you need up-to-date details, external facts, or
    information not already known or present in the conversation. Formulate
    concise, specific search queries rather than full conversational sentences.

    Args:
        query: Search terms or a focused phrase to look up on the web.

    Returns:
        Search results returned by Tavily as a string.
    """
    print(f"Searching for {query}")
    return tavily.search(query=query)


def get_agent():
    llm = ChatOpenAI(temperature=0, model="gpt-4o-mini")
    # tools = [search]
    tools = [TavilySearch()]
    return create_agent(model=llm, tools=tools)


def main():
    check_api_key()
    print("Hello from learn-langchain! - Search Agent")

    agent = get_agent()
    result = agent.invoke(
        {"messages": HumanMessage(content="What is the weather in Tokyo?")}
    )

    print(result)


if __name__ == "__main__":
    main()
