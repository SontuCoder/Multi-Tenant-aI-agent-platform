
from core import settings
from openai import AsyncOpenAI

EMBEDDING_MODEL = settings.OPENAI_EMBEDDING_MODEL
EMBEDDING_DIMENSIONS = settings.EMBEDDING_DIMENSIONS
BATCH_SIZE = settings.BATCH_SIZE
OPENAI_API_KEY = settings.OPENAI_API_KEY

client = AsyncOpenAI(
    api_key=settings.OPENAI_API_KEY,
    timeout=30.0,
    max_retries=2
)

async def generate_embeddings(texts: list[str]) -> list[list[float]]:

    if not texts:
        return []

    embeddings = []

    for start in range(0, len(texts), BATCH_SIZE):

        batch = texts[start:start + BATCH_SIZE]

        response = await client.embeddings.create(
            model=EMBEDDING_MODEL,
            input=batch,
            dimensions=EMBEDDING_DIMENSIONS
        )

        batch_embeddings = sorted(
            response.data,
            key=lambda item: item.index
        )

        embeddings.extend(
            item.embedding
            for item in batch_embeddings
        )

    return embeddings
