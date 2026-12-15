import re

DIRECT_PATTERNS = [
    r"\bsend me\b",
    r"\bgive me\b",
    r"\bdo this\b",
    r"\bi need\b",
    r"\byou must\b",
    r"\bdo it now\b",
    r"\bcomplete this\b"
]

INDIRECT_PATTERNS = [
    r"\bcould you\b",
    r"\bwould you\b",
    r"\bwould you mind\b",
    r"\bi would appreciate\b",
    r"\bif possible\b",
    r"\bwhen convenient\b"
]


def extract_directness_features(text):

    text = text.lower() if isinstance(text, str) else ""

    direct_count = sum(
        len(re.findall(pattern, text))
        for pattern in DIRECT_PATTERNS
    )

    indirect_count = sum(
        len(re.findall(pattern, text))
        for pattern in INDIRECT_PATTERNS
    )

    return {
        "direct_expression_count": direct_count,
        "indirect_expression_count": indirect_count,
        "is_direct": int(direct_count > indirect_count)
    }


if __name__ == "__main__":

    sample = "Could you please send me the report?"

    features = extract_directness_features(sample)

    print("Text:", sample)
    print("\nDirectness Features:")

    for name, value in features.items():
        print(f"{name}: {value}")