import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

nltk.download("vader_lexicon")

analyzer = SentimentIntensityAnalyzer()


def analyze_sentiment(text):
    scores = analyzer.polarity_scores(text)

    compound = scores["compound"]

    if compound >= 0.05:
        sentiment = "Positive"
    elif compound <= -0.05:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return sentiment, scores


if __name__ == "__main__":

    message = "I really appreciate your help. Could you send the report?"

    sentiment, scores = analyze_sentiment(message)

    print("Original Message:", message)
    print("Sentiment:", sentiment)
    print("Scores:", scores)