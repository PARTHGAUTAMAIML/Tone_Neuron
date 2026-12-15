import pandas as pd

DATASET_PATH = "ai_engine/dataset/tone_neuron_dataset.csv"


def inspect_dataset():

    df = pd.read_csv(DATASET_PATH)

    print("\n========== DATASET OVERVIEW ==========")

    print("\nShape:")
    print(df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nFirst 5 Records:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Records:")
    print(df.duplicated().sum())

    print("\nContext Distribution:")
    print(df["context"].value_counts())

    print("\nCulture Distribution:")
    print(df["target_culture"].value_counts())

    print("\nDataset Information:")
    print(df.info())


if __name__ == "__main__":
    inspect_dataset()