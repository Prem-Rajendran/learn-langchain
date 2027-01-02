import os

from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec

PINECONE_API_KEY_NAME = "PINECONE_API_KEY"
PINECONE_INDEX_NAME = "documentation-helper-index"

_pc: Pinecone | None = None

load_dotenv()


def check_api_key() -> None:
    pinecone_api_key = os.getenv(PINECONE_API_KEY_NAME)

    if not pinecone_api_key:
        raise ValueError(f"{PINECONE_API_KEY_NAME} is not set")


def init_pinecone() -> Pinecone:
    global _pc
    if _pc is None:
        check_api_key()
        _pc = Pinecone(api_key=os.getenv(PINECONE_API_KEY_NAME))


def check_pinecone_index() -> bool:
    init_pinecone()

    if _pc.has_index(PINECONE_INDEX_NAME):
        return True

    raise ValueError(
        f"Pinecone Index '{PINECONE_INDEX_NAME}' does not exist. Run create_index.py"
    )


def create_pinecone_index() -> None:
    init_pinecone()

    if _pc.has_index(PINECONE_INDEX_NAME):
        print(
            f"Pinecone Index '{PINECONE_INDEX_NAME}' already exist. Deleting Index..."
        )
        _pc.delete_index(PINECONE_INDEX_NAME)

    _pc.create_index(
        name=PINECONE_INDEX_NAME,
        vector_type="dense",
        dimension=1536,
        metric="cosine",
        spec=ServerlessSpec(cloud="aws", region="us-east-1"),
    )

    print(f"Pinecone index '{PINECONE_INDEX_NAME}' created successfully")


def main():
    print("Hello from learn-langchain! - Documentation Helper: Create Pinecone Index")
    create_pinecone_index()


if __name__ == "__main__":
    main()
