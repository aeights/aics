from typing import List
from ollama import Client

client = Client(host="http://localhost:11434")

EMBEDDING_MODEL = "nomic-embed-text"


def embed_text(text: str) -> List[float]:
    response = client.embed(
        model=EMBEDDING_MODEL,
        input=text.replace("\n", " "),
    )

    return response["embeddings"][0]


def embed_batch(texts: List[str]) -> List[List[float]]:
    response = client.embed(
        model=EMBEDDING_MODEL,
        input=[t.replace("\n", " ") for t in texts],
    )

    return response["embeddings"]