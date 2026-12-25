from dotenv import load_dotenv
import os

def main():
    load_dotenv()
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        raise ValueError("API KEY is not set")

    print("Hello from learn-langchain!")

if __name__ == "__main__":
    main()
