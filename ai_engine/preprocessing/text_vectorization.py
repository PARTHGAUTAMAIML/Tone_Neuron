from sklearn.feature_extraction.text import TfidfVectorizer


def convert_text_to_vectors(messages):

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(messages)

    return vectors, vectorizer


if __name__ == "__main__":

    messages = [
        "Please send the report.",
        "Could you please review the report?",
        "Send the important document.",
        "I would appreciate your help."
    ]

    vectors, vectorizer = convert_text_to_vectors(messages)

    print("Vocabulary:")
    print(vectorizer.get_feature_names_out())

    print("\nTF-IDF Matrix:")
    print(vectors.toarray())

    print("\nMatrix Shape:")
    print(vectors.shape)