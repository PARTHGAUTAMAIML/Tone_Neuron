import re

FORMAL_PATTERNS = [
    r"\bdear\b",
    r"\bkindly\b",
    r"\bi would appreciate\b",
    r"\bregarding\b",
    r"\bsincerely\b",
    r"\byours faithfully\b",
    r"\bwould you be able to\b"
]

INFORMAL_PATTERNS = [
    r"\bhey\b",
    r"\bhi there\b",
    r"\bthanks a lot\b",
    r"\bgotta\b",
    r"\bwanna\b",
    r"\byeah\b",
    r"\bno worries\b"
]


def extract_formality_features(text):

    text = text.lower() if isinstance(text, str) else ""

    formal_count = sum(
        len(re.findall(pattern, text))
        for pattern in FORMAL_PATTERNS
    )

    informal_count = sum(
        len(re.findall(pattern, text))
        for pattern in INFORMAL_PATTERNS
    )

    return {
        "formal_expression_count": formal_count,
        "informal_expression_count": informal_count,
        "is_formal": int(formal_count > informal_count)
    }


if __name__ == "__main__":

    sample = "Dear Professor, I would appreciate your feedback."

    result = extract_formality_features(sample)

    print("Text:", sample)
    print("\nFormality Features:")

    for feature, value in result.items():
        print(f"{feature}: {value}")
        