from dotenv import load_dotenv
import os

load_dotenv()


def check_api_key() -> None:
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        raise ValueError("API KEY is not set")


def main():
    check_api_key()
    print("Hello from learn-langchain! - ReAct Loop")


if __name__ == "__main__":
    main()
