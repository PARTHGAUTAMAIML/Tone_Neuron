import pandas as pd

DATASET_PATH = "ai_engine/dataset/tone_neuron_dataset.csv"

REQUIRED_COLUMNS = [
    "original_msg",
    "context",
    "target_culture",
    "rewritten_msg",
    "change_reason"
]

VALID_CONTEXTS = [
    "email_to_professor",
    "email_to_manager",
    "slack_to_peer",
    "rental_inquiry"
]

VALID_CULTURES = [
    "USA",
    "Germany",
    "Japan"
]


def validate_dataset():

    df = pd.read_csv(DATASET_PATH)

    print("\n===== DATASET VALIDATION =====")

    # Check required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        print("Missing columns:", missing_columns)
        return

    print("Column structure: PASS")

    # Check missing values
    missing_values = df[REQUIRED_COLUMNS].isnull().sum()

    print("\nMissing values:")
    print(missing_values)

    # Check duplicate rows
    duplicates = df.duplicated().sum()

    print("\nDuplicate rows:", duplicates)

    # Check empty messages
    empty_messages = (
        df["original_msg"].fillna("").str.strip().eq("")
        | df["rewritten_msg"].fillna("").str.strip().eq("")
    ).sum()

    print("Empty messages:", empty_messages)

    # Check invalid contexts
    invalid_contexts = ~df["context"].isin(VALID_CONTEXTS)

    print("Invalid contexts:", invalid_contexts.sum())

    # Check invalid cultures
    invalid_cultures = ~df["target_culture"].isin(VALID_CULTURES)

    print("Invalid cultures:", invalid_cultures.sum())

    print("\n===== VALIDATION COMPLETE =====")


if __name__ == "__main__":
    validate_dataset()
    