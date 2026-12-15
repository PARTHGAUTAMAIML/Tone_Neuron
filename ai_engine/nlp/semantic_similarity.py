from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_similarity(original, rewritten):

    sentences = [original, rewritten]

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(sentences)

    similarity = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )[0][0]

    return {
        "similarity_score": round(float(similarity), 3),
        "similarity_percentage": round(float(similarity) * 100, 2)
    }


if __name__ == "__main__":

    original = "Please send me the project report tomorrow."

    rewritten = "Could you kindly share the project report by tomorrow?"

    result = calculate_similarity(original, rewritten)

    print("\n===== SEMANTIC SIMILARITY =====")

    for key, value in result.items():
        print(f"{key}: {value}")