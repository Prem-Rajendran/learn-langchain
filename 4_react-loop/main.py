import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage, SystemMessage, ToolMessage
from langsmith import traceable
from tools import apply_discount, get_product_price, search_product

PROJECT_NAME = "react-loop"
ENABLE_TRACING = "false"
MODEL = "openai:gpt-6-luna"
MAX_ITERATION = 10

load_dotenv()
os.environ["LANGSMITH_PROJECT"] = PROJECT_NAME
os.environ["LANGSMITH_TRACING"] = ENABLE_TRACING


def load_system_message() -> str:
    with open("4_react-loop/system-message.txt", "r") as file:
        return file.read()


def check_api_key() -> None:
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        raise ValueError("API KEY is not set")


@traceable(name="Langchain Agent Loop")
def run_agent(question: str):
    tools = [get_product_price, apply_discount, search_product]
    tools_dict = {t.name: t for t in tools}
    llm = init_chat_model(model=MODEL).bind_tools(tools)

    print("Question: ", question)
    print("=" * 60)

    messages = [
        SystemMessage(content=load_system_message()),
        HumanMessage(content=question),
    ]

    for iteration in range(1, MAX_ITERATION + 1):
        print("=" * 60)
        print(f"Iteration - {iteration}")
        ai_message = llm.invoke(messages)
        tool_calls = ai_message.tool_calls

        if not tool_calls:
            print("=" * 60)
            print("Agent Run Completed\n\n")
            return ai_message.content[0].get("text")

        for tool_call in tool_calls:
            tool_name = tool_call.get("name")
            tool_args = tool_call.get("args", {})
            tool_call_id = tool_call.get("id")
            print(f"[Tool Selected] {tool_name} with args {tool_args}")

            tool_to_use = tools_dict.get(tool_name)

            if tool_to_use is None:
                raise ValueError(f"Tool '{tool_name}' not found")

            observation = tool_to_use.invoke(tool_args)

            print(f"[Tool Result] {observation}")

            messages.append(ai_message)
            messages.append(
                ToolMessage(content=str(observation), tool_call_id=tool_call_id)
            )

    print("ERROR: MAX Iterations reached without a final answer")
    return None


def main():
    check_api_key()
    print("Hello from learn-langchain! - ReAct Loop")
    print("Project Name =", os.getenv("LANGSMITH_PROJECT"))

    # Example 2: Specific query -> search_products -> get_product_price -> apply_discount -> final answer
    specific_query = "User: What is the price of a keyboard after gold discount?"
    print("\n\n\n")
    print("Assistant:", run_agent(specific_query))


if __name__ == "__main__":
    main()
