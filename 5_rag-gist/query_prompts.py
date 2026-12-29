from typing import List, Tuple

_QUERY_1 = "What is a pinecone in machine learning?"
_QUERY_2 = "What are the benifits of using pinecone?"
_QUERY_3 = "Does Postgres have a vector search functionality"
_QUERY_4 = "Can you give me a summary of all"
_QUERY_5 = ""

_VALID_STATUS = "Valid"
_INVALID_STATUS = "Invalid"

HUMAN_PROMPTS: List[Tuple[str, str]] = [
    (_QUERY_1, _VALID_STATUS),
    (_QUERY_2, _VALID_STATUS),
    (_QUERY_3, _INVALID_STATUS),
    (_QUERY_4, _INVALID_STATUS),
    (_QUERY_5, _INVALID_STATUS),
]
