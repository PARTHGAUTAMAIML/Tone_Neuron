import re


NEGATION_WORDS = [
    "not", "never", "no", "don't",
    "doesn't", "didn't", "cannot",
    "can't", "won't", "shouldn't"
]

TIME_WORDS = [
    "today", "tomorrow", "yesterday",
    "tonight", "morning", "evening",
    "monday", "tuesday", "wednesday",
    "thursday", "friday", "saturday", "sunday"
]


def extract_critical_information(text):

    text = text.lower() if isinstance(text, str) else ""

    # Extract numbers
    numbers = re.findall(r"\b\d+(?:\.\d+)?\b", text)

    # Extract negation words
    negations = [
        word for word in NEGATION_WORDS
        if re.search(r"\b" + re.escape(word) + r"\b", text)
    ]

    # Extract time expressions
    time_expressions = [
        word for word in TIME_WORDS
        if re.search(r"\b" + re.escape(word) + r"\b", text)
    ]

    return {
        "numbers": sorted(numbers),
        "negations": sorted(negations),
        "time_expressions": sorted(time_expressions)
    }


def compare_critical_information(original, rewritten):

    original_info = extract_critical_information(original)
    rewritten_info = extract_critical_information(rewritten)

    differences = {}

    for category in original_info:

        if original_info[category] != rewritten_info[category]:
            differences[category] = {
                "original": original_info[category],
                "rewritten": rewritten_info[category]
            }

    return {
        "preservation_check": "PASS" if not differences else "REVIEW REQUIRED",
        "differences": differences
    }


if __name__ == "__main__":

    original = "Do not submit the report before 15 December."

    rewritten = "Please submit the report by 15 December."

    result = compare_critical_information(
        original,
        rewritten
    )

    print("\n===== CRITICAL INFORMATION CHECK =====")

    for key, value in result.items():
        print(f"{key}: {value}")