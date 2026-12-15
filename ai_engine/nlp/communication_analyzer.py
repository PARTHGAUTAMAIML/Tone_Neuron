from ai_engine.nlp.politeness_features import extract_politeness_features
from ai_engine.nlp.directness_features import extract_directness_features
from ai_engine.nlp.formality_features import extract_formality_features
from ai_engine.nlp.hierarchy_features import extract_hierarchy_features
from ai_engine.nlp.context_detection import detect_context


def analyze_communication(text, context=None):

    # Detect context if not provided
    if context is None:
        context_result = detect_context(text)
        context = context_result["predicted_context"]
    else:
        context_result = {
            "predicted_context": context
        }

    # Extract linguistic features
    politeness = extract_politeness_features(text)

    directness = extract_directness_features(text)

    formality = extract_formality_features(text)

    hierarchy = extract_hierarchy_features(
        text, context
    )

    return {
        "context": context_result,
        "politeness": politeness,
        "directness": directness,
        "formality": formality,
        "hierarchy": hierarchy
    }


if __name__ == "__main__":

    message = "Dear Professor, could you please review my assignment?"

    result = analyze_communication(message)

    print("\n===== TONE NEURON ANALYSIS =====")

    for category, features in result.items():

        print(f"\n{category.upper()}")

        for name, value in features.items():
            print(f"{name}: {value}")