import joblib
import os

MODEL_PATH = "ai_engine/ml_models/tone_model.pkl"


def predict_tone(message):

    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            "Model not found. Train the model first."
        )

    model = joblib.load(MODEL_PATH)

    prediction = model.predict([message])[0]

    probabilities = model.predict_proba([message])[0]

    confidence = max(probabilities)

    return {
        "message": message,
        "predicted_tone": prediction,
        "confidence": round(float(confidence) * 100, 2)
    }


if __name__ == "__main__":

    message = input("Enter your message: ")

    result = predict_tone(message)

    print("\n===== TONE NEURON PREDICTION =====")

    for key, value in result.items():
        print(f"{key}: {value}")
        