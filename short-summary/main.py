from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()

def check_api_key() -> None:
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        raise ValueError("API KEY is not set")

def load_information() -> str:
    with open("short-summary/information.txt", "r") as file:
        return file.read()

def load_summary_template() -> str:
    with open("short-summary/summary_template.txt", "r") as file:
        return file.read()

def main():
    check_api_key()

    information = load_information()
    summary_template = load_summary_template()

    summary_prompt = PromptTemplate(
        template=summary_template,
        input_variables=["information", "facts_count"],
    )

    llm = ChatOpenAI(temperature=0, model="gpt-4o-mini")
    chain = summary_prompt | llm
    response = chain.invoke(input={
        "information": information,
        "facts_count": 10
    })

    print(response.content)


    
if __name__ == "__main__":
    main()