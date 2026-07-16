import math


def cosine_similarity(
    embedding1: list[float],
    embedding2: list[float],
) -> float:

    dot = sum(a * b for a, b in zip(embedding1, embedding2))

    norm1 = math.sqrt(sum(a * a for a in embedding1))
    norm2 = math.sqrt(sum(b * b for b in embedding2))

    if norm1 == 0 or norm2 == 0:
        return 0.0

    return dot / (norm1 * norm2)
