import os
from multiprocessing import context
from operator import itemgetter
from typing import List

from dotenv import load_dotenv
from langchain.messages import SystemMessage
from langchain_core.documents import Document
from langchain_core.messages import HumanMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import (
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    SystemMessagePromptTemplate,
)
from langchain_core.runnables import RunnablePassthrough
from langchain_core.vectorstores import VectorStoreRetriever
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore
from query_prompts import HUMAN_PROMPTS

MODEL = "gpt-6-luna"
INDEX_NAME = "medium-blogs-embeddings-index"
PROJECT_NAME = "RAG-GIST"
ENABLE_TRACING = "false"
OPENAI_API_KEY_NAME = "OPENAI_API_KEY"
PINECONE_API_KEY_NAME = "PINECONE_API_KEY"

load_dotenv()
os.environ["LANGSMITH_PROJECT"] = PROJECT_NAME
os.environ["LANGSMITH_TRACING"] = ENABLE_TRACING


def check_api_key() -> None:
    openai_api_key = os.getenv(OPENAI_API_KEY_NAME)
    pinecone_api_key = os.getenv(PINECONE_API_KEY_NAME)

    if not openai_api_key:
        raise ValueError(f"{OPENAI_API_KEY_NAME} is not set")

    if not pinecone_api_key:
        raise ValueError(f"{PINECONE_API_KEY_NAME} is not set")


def get_prompt_template() -> str:
    with open("5_rag-gist/prompt_template.txt", "r") as file:
        return file.read()


def get_system_prompt() -> str:
    with open("5_rag-gist/system_prompt.txt", "r") as file:
        return file.read()


def get_retriever() -> VectorStoreRetriever:
    print("Initialising Embeddings...")
    embeddings = OpenAIEmbeddings()
    vectorstore = PineconeVectorStore(index_name=INDEX_NAME, embedding=embeddings)

    return vectorstore.as_retriever(search_kwargs={"k": 3})


def format_docs(docs: List[Document]) -> str:
    return "\n\n".join(doc.page_content for doc in docs)


def run_rag_pipeline_without_lcel(
    llm: ChatOpenAI, retriever: VectorStoreRetriever
) -> None:
    system_message = SystemMessage(content=get_system_prompt())
    human_message = HumanMessagePromptTemplate.from_template(get_prompt_template())

    for query, status in HUMAN_PROMPTS:
        print("=" * 60)
        print(f"Query: {query}")
        print(f"Status: {status}")
        print("=" * 60)
        print("\n")

        docs = retriever.invoke(query)
        context = format_docs(docs)

        template = ChatPromptTemplate.from_messages([system_message, human_message])

        message = template.format_messages(context=context, question=query)

        response = llm.invoke(message)
        print(f"Response: {response.content}\n")
        print("=" * 60)


def raw_llm_run(llm: ChatOpenAI):
    query, status = HUMAN_PROMPTS[0]

    print("=" * 60)
    print(f"Query: {query}")
    print(f"Status: {status}")
    print("=" * 60)
    print("\n")

    response = llm.invoke(HumanMessage(content=query))

    print(f"Response: {response.content}\n")


def run_rag_pipeline_with_lcel(
    llm: ChatOpenAI, retriever: VectorStoreRetriever
) -> None:
    system_message = SystemMessage(content=get_system_prompt())
    human_message = HumanMessagePromptTemplate.from_template(get_prompt_template())

    for query, status in HUMAN_PROMPTS:
        print("=" * 60)
        print(f"Query: {query}")
        print(f"Status: {status}")
        print("=" * 60)
        print("\n")

        template = ChatPromptTemplate.from_messages([system_message, human_message])

        parser = StrOutputParser()

        chain_input = {"question": query.strip()}
        retrieval_chain = (
            RunnablePassthrough.assign(
                context=itemgetter("question") | retriever | format_docs
            )
            | template
            | llm
            | parser
        )

        response = retrieval_chain.invoke(chain_input)
        print(f"Response: {response}\n")
        print("=" * 60)


def main():
    print("Hello from learn-langchain!")
    check_api_key()

    llm = ChatOpenAI(model=MODEL)
    retriever = get_retriever()
    # raw_llm_run(llm)
    # run_rag_pipeline_without_lcel(llm, retriever)
    run_rag_pipeline_with_lcel(llm, retriever)


if __name__ == "__main__":
    main()
