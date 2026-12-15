from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# Load pretrained embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embedding(text):

    embedding = model.encode(text)

    return embedding


def compare_sentences(original, rewritten):

    original_embedding = generate_embedding(original)

    rewritten_embedding = generate_embedding(rewritten)

    similarity = cosine_similarity(
        [original_embedding],
        [rewritten_embedding]
    )[0][0]

    return {
        "similarity_score": round(float(similarity), 4),
        "similarity_percentage": round(
            float(similarity) * 100, 2
        )
    }


if __name__ == "__main__":

    original = "Send me the project report tomorrow."

    rewritten = "Could you please share the project report by tomorrow?"

    result = compare_sentences(original, rewritten)

    print("\n===== SENTENCE EMBEDDINGS =====")

    print("Original:", original)
    print("Rewritten:", rewritten)

    for key, value in result.items():
        print(f"{key}: {value}")