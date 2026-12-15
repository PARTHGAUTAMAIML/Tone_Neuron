from ai_engine.nlp.context_detection import detect_context
from ai_engine.nlp.cultural_guidance import get_cultural_guidance


def generate_guidance(message, target_culture):

    # Step 1: Detect communication context
    context_result = detect_context(message)

    context = context_result["predicted_context"]

    if context in ["unknown", "ambiguous"]:
        return {
            "status": "uncertain",
            "context": context,
            "message": "Communication context could not be identified reliably."
        }

    # Step 2: Get cultural guidance
    cultural_rules = get_cultural_guidance(target_culture)

    if "error" in cultural_rules:
        return cultural_rules

    # Step 3: Context-specific guidance
    context_guidance = {
        "email_to_professor":
            "Maintain a respectful and professional tone.",

        "email_to_manager":
            "Use clear, professional and respectful language.",

        "slack_to_peer":
            "Keep communication friendly and collaborative.",

        "rental_inquiry":
            "Use polite and clear language when discussing accommodation."
    }

    return {
        "status": "success",
        "detected_context": context,
        "target_culture": target_culture.upper(),
        "context_guidance": context_guidance[context],
        "cultural_guidance": cultural_rules
    }


if __name__ == "__main__":

    message = input("Enter your message: ")
    culture = input("Enter target culture (USA/Japan/Germany): ")

    result = generate_guidance(message, culture)

    print("\n========== TONE NEURON GUIDANCE ==========")

    for key, value in result.items():
        print(f"\n{key}: {value}")