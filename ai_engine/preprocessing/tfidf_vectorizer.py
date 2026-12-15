import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer


DATASET_PATH = "ai_engine/dataset/tone_neuron_dataset.csv"

MODEL_PATH = "ai_engine/ml_models/tfidf_vectorizer.pkl"


def train_vectorizer():

    df = pd.read_csv(DATASET_PATH)

    texts = df["original_msg"].fillna("").astype(str)

    # Initialize TF-IDF
    vectorizer = TfidfVectorizer(
        max_features=500,
        ngram_range=(1, 2),
        lowercase=True
    )

    # Convert text into numerical vectors
    vectors = vectorizer.fit_transform(texts)

    # Save vectorizer
    joblib.dump(vectorizer, MODEL_PATH)

    print("TF-IDF training completed!")

    print("Number of messages:", len(texts))
    print("Vocabulary size:", len(vectorizer.vocabulary_))
    print("Vector shape:", vectors.shape)

    print("\nSample vocabulary:")
    print(list(vectorizer.vocabulary_.keys())[:15])


if __name__ == "__main__":
    train_vectorizer()