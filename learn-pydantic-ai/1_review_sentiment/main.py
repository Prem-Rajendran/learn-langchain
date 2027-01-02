from typing import List

from dotenv import load_dotenv
from models import Sentiment
from pydantic_ai import Agent, RunContext

from common.config_helper import (
    OPENAI_API_KEY_NAME,
    OPENAI_MODEL_NAME,
    check_config_key,
    get_config_key,
)
from common.decorators import pretty_print, timer

load_dotenv()

MODEL = get_config_key(OPENAI_MODEL_NAME)

agent = Agent(model=MODEL, output_type=Sentiment)


@agent.tool
def recent_review(ctx: RunContext, product: str) -> List[str]:
    """Fetch recent review snippets for a product."""
    return ["The new release fixed everything I complained about!"]


@timer
@pretty_print(message="Hello from learn-pydantic-ai! - Review Sentiment")
def main():
    user_prompt = "How are people feeling about the Extract app?"
    print(f"User Prompt: {user_prompt}")
    result = agent.run_sync(user_prompt=user_prompt)
    print("Response: ", result.output)


if __name__ == "__main__":
    check_config_key(OPENAI_API_KEY_NAME)
    main()
