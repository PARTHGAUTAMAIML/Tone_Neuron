def detect_politeness(text):

    text_lower = text.lower()

    polite_phrases = [
        "please",
        "could you",
        "would you",
        "may i",
        "i would appreciate",
        "thank you",
        "kindly",
        "if possible"
    ]

    demanding_phrases = [
        "do it now",
        "immediately",
        "you must",
        "i demand",
        "no excuses"
    ]

    polite_score = sum(
        phrase in text_lower for phrase in polite_phrases
    )

    demanding_score = sum(
        phrase in text_lower for phrase in demanding_phrases
    )

    if polite_score > demanding_score:
        result = "Polite"
    elif demanding_score > polite_score:
        result = "Potentially Demanding"
    else:
        result = "Neutral or Uncertain"

    return result


if __name__ == "__main__":

    messages = [
        "Could you please send me the report?",
        "Send me the report immediately.",
        "I would appreciate your help.",
        "The meeting is tomorrow."
    ]

    for message in messages:
        print("\nMessage:", message)
        print("Politeness:", detect_politeness(message))