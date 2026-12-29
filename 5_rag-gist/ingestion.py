import os
from typing import List

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_openai.embeddings import OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore
from langchain_text_splitters import CharacterTextSplitter
from langchain_unstructured import UnstructuredLoader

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


def load() -> List[Document]:
    print("Loading Documents...")
    loader = UnstructuredLoader(
        file_path="5_rag-gist/blog.txt",
        chunking_strategy="basic",
        max_characters=1000000,
    )

    documents = loader.load()
    print(f"Loaded {len(documents)} Documents")
    return documents


def chunk() -> List[Document]:
    print("Chunking...")
    text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)
    texts = text_splitter.split_documents(documents=load())
    print(f"Created {len(texts)} chunks")
    return texts


def ingest():
    print("Ingesting...")
    embeddings = OpenAIEmbeddings(openai_api_type=os.getenv(OPENAI_API_KEY_NAME))
    PineconeVectorStore.from_documents(
        documents=chunk(), embedding=embeddings, index_name=INDEX_NAME
    )
    print("Finished - Data Ingested")


def main():
    check_api_key()
    print("Hello from learn-langchain! - RAG GIST: Ingestion")
    ingest()


if __name__ == "__main__":
    main()
