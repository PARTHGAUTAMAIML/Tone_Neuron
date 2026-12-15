CULTURAL_GUIDANCE = {
    "USA": {
        "directness": "Clear and direct communication is often appropriate.",
        "formality": "Professional communication can be polite without being overly formal.",
        "hierarchy": "Use respectful language when communicating with professors or managers."
    },

    "Japan": {
        "directness": "Consider using tactful and indirect wording when appropriate.",
        "formality": "Formal language may be suitable in professional communication.",
        "hierarchy": "Show appropriate respect when communicating with senior people."
    },

    "Germany": {
        "directness": "Clear and explicit communication is often valued.",
        "formality": "Maintain a professional tone in formal situations.",
        "hierarchy": "Use respectful language in professional settings."
    }
}


def get_cultural_guidance(culture):

    culture = culture.strip().upper()

    if culture not in CULTURAL_GUIDANCE:
        return {"error": "Culture not supported."}

    return CULTURAL_GUIDANCE[culture]


if __name__ == "__main__":

    culture = input("Enter culture (USA/Japan/Germany): ")

    guidance = get_cultural_guidance(culture)

    print("\nCultural Guidance:")

    for category, explanation in guidance.items():
        print(f"{category}: {explanation}")