from nltk.sentiment import SentimentIntensityAnalyzer
import nltk


def analyze_sentiment(text):

    try:
        analyzer = SentimentIntensityAnalyzer()

    except LookupError:
        nltk.download("vader_lexicon")
        analyzer = SentimentIntensityAnalyzer()

    scores = analyzer.polarity_scores(text)

    compound = scores["compound"]

    if compound >= 0.05:
        sentiment = "Positive"

    elif compound <= -0.05:
        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    return {
        "sentiment": sentiment,
        "positive_score": scores["pos"],
        "negative_score": scores["neg"],
        "neutral_score": scores["neu"],
        "compound_score": compound
    }


if __name__ == "__main__":

    message = input("Enter your message: ")

    result = analyze_sentiment(message)

    print("\n===== SENTIMENT ANALYSIS =====")

    for key, value in result.items():
        print(f"{key}: {value}")