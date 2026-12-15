import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

DATASET_PATH = "ai_engine/dataset/tone_neuron_dataset.csv"
MODEL_NAME = "all-MiniLM-L6-v2"


class SemanticRetriever:

    def __init__(self):
        self.model = SentenceTransformer(MODEL_NAME)

        self.dataset = pd.read_csv(DATASET_PATH)

        self.dataset = self.dataset.dropna(
            subset=["original_msg", "rewritten_msg"]
        )

        self.embeddings = self.model.encode(
            self.dataset["original_msg"].tolist(),
            normalize_embeddings=True
        )

    def retrieve_examples(
        self,
        user_message,
        target_culture,
        context,
        top_k=3
    ):

        results = self.dataset[
            (self.dataset["target_culture"].str.lower() == target_culture.lower())
            &
            (self.dataset["context"].str.lower() == context.lower())
        ].copy()

        if results.empty:
            return results

        query_embedding = self.model.encode(
            [user_message],
            normalize_embeddings=True
        )

        selected_indices = results.index.tolist()

        similarities = cosine_similarity(
            query_embedding,
            self.embeddings[selected_indices]
        )[0]

        results["similarity"] = similarities

        return results.sort_values(
            by="similarity",
            ascending=False
        ).head(top_k)


if __name__ == "__main__":

    retriever = SemanticRetriever()

    message = input("Enter message: ")
    culture = input("Enter target culture (USA/Japan/Germany): ")
    context = input("Enter context: ")

    examples = retriever.retrieve_examples(
        message,
        culture,
        context
    )

    print("\nRetrieved Examples:")
    print(examples.to_string(index=False))