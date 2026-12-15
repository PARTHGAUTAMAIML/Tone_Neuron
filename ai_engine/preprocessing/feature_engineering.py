import pandas as pd

from ai_engine.nlp.communication_analyzer import (
    analyze_communication
)


def extract_features(text, context):

    analysis = analyze_communication(text, context)

    features = {}

    # Politeness features
    features.update(analysis["politeness"])

    # Directness features
    features.update(analysis["directness"])

    # Formality features
    features.update(analysis["formality"])

    # Hierarchy features
    features.update(analysis["hierarchy"])

    return features


def create_feature_dataset():

    dataset = pd.read_csv(
        "ai_engine/dataset/tone_neuron_dataset.csv"
    )

    feature_rows = []

    for _, row in dataset.iterrows():

        features = extract_features(
            row["original_msg"],
            row["context"]
        )

        features["target_culture"] = row["target_culture"]

        feature_rows.append(features)

    feature_df = pd.DataFrame(feature_rows)

    feature_df.to_csv(
        "ai_engine/dataset/extracted_features.csv",
        index=False
    )

    print("Feature engineering completed!")
    print("\nExtracted Feature Dataset:")
    print(feature_df.head())


if __name__ == "__main__":
    create_feature_dataset()