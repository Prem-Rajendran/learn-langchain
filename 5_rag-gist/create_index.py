import os

from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec

PINECONE_API_KEY_NAME = "PINECONE_API_KEY"
INDEX_NAME = "medium-blogs-embeddings-index"

load_dotenv()


def check_api_key() -> None:
    pinecone_api_key = os.getenv(PINECONE_API_KEY_NAME)

    if not pinecone_api_key:
        raise ValueError(f"{PINECONE_API_KEY_NAME} is not set")


def create_pinecone_index() -> Pinecone:
    pc = Pinecone(api_key=os.getenv(PINECONE_API_KEY_NAME))

    if pc.has_index(INDEX_NAME):
        print(f"Index '{INDEX_NAME}' found. Deleting..")
        pc.delete_index(INDEX_NAME)

    pc.create_index(
        name=INDEX_NAME,
        vector_type="dense",
        dimension=1536,
        metric="cosine",
        spec=ServerlessSpec(cloud="aws", region="us-east-1"),
    )

    print(f"Pinecone Index '{INDEX_NAME}' Created Successfully")
    return pc


def main():
    print("Hello from learn-langchain! - RAG GIST: Create Pinecone Index")
    check_api_key()
    create_pinecone_index()


if __name__ == "__main__":
    main()
