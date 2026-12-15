from ai_engine.nlp.communication_analyzer import analyze_communication
from ai_engine.nlp.sentiment_analyzer import analyze_sentiment
from ai_engine.nlp.meaning_preservation import check_meaning_preservation
from ai_engine.nlp.semantic_similarity import calculate_similarity
from ai_engine.nlp.critical_information import compare_critical_information


def analyze_message_pair(original, rewritten, context):

    print("\n===== ORIGINAL MESSAGE ANALYSIS =====")

    original_analysis = analyze_communication(
        original, context
    )

    print("\n===== REWRITTEN MESSAGE ANALYSIS =====")

    rewritten_analysis = analyze_communication(
        rewritten, context
    )

    print("\n===== SENTIMENT ANALYSIS =====")

    sentiment = analyze_sentiment(rewritten)

    print("\n===== MEANING PRESERVATION =====")

    meaning = check_meaning_preservation(
        original, rewritten
    )

    similarity = calculate_similarity(
        original, rewritten
    )

    print("\n===== CRITICAL INFORMATION CHECK =====")

    critical_info = compare_critical_information(
        original, rewritten
    )

    return {
        "original_analysis": original_analysis,
        "rewritten_analysis": rewritten_analysis,
        "sentiment": sentiment,
        "meaning_preservation": meaning,
        "similarity": similarity,
        "critical_information": critical_info
    }


if __name__ == "__main__":

    original = input("Enter original message: ")

    rewritten = input("Enter rewritten message: ")

    context = input(
        "Enter context (email_to_professor/email_to_manager/"
        "slack_to_peer/rental_inquiry): "
    )

    result = analyze_message_pair(
        original,
        rewritten,
        context
    )

    print("\n========== TONE NEURON REPORT ==========")

    for category, details in result.items():

        print(f"\n{category.upper()}")

        if isinstance(details, dict):

            for key, value in details.items():
                print(f"{key}: {value}")

        else:
            print(details)

    print("\n========== ANALYSIS COMPLETED ==========")