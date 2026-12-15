import re

RESPECT_PATTERNS = [
    r"\bdear professor\b",
    r"\bdear sir\b",
    r"\bdear madam\b",
    r"\brespected\b",
    r"\bi would appreciate your guidance\b",
    r"\bmay i ask\b",
    r"\bthank you for your guidance\b",
    r"\bwith respect\b"
]

AUTHORITY_CONTEXTS = [
    "email_to_professor",
    "email_to_manager"
]


def extract_hierarchy_features(text, context):

    text = text.lower() if isinstance(text, str) else ""

    respect_count = sum(
        len(re.findall(pattern, text))
        for pattern in RESPECT_PATTERNS
    )

    authority_context = int(context in AUTHORITY_CONTEXTS)

    return {
        "respect_expression_count": respect_count,
        "authority_context": authority_context,
        "has_respect_expression": int(respect_count > 0)
    }


if __name__ == "__main__":

    sample = "Dear Professor, I would appreciate your guidance."

    context = "email_to_professor"

    result = extract_hierarchy_features(sample, context)

    print("Text:", sample)
    print("Context:", context)

    print("\nHierarchy Features:")

    for feature, value in result.items():
        print(f"{feature}: {value}")