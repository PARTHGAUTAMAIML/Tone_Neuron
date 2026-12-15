from pathlib import Path

BASE_DIR = Path("ai_engine")

folders = [
    "dataset",
    "preprocessing",
    "ml_models",
    "nlp",
    "deep_learning",
    "computer_vision",
    "generative_ai",
    "evaluation"
]

files = {
    "main.py": "",
    "preprocessing/__init__.py": "",
    "preprocessing/text_cleaning.py": "",
    "preprocessing/tokenization.py": "",
    "ml_models/__init__.py": "",
    "ml_models/tone_classifier.py": "",
    "nlp/__init__.py": "",
    "nlp/sentiment_analysis.py": "",
    "nlp/politeness_detection.py": "",
    "deep_learning/__init__.py": "",
    "computer_vision/__init__.py": "",
    "generative_ai/__init__.py": "",
    "evaluation/__init__.py": "",
    "evaluation/model_evaluation.py": ""
}

for folder in folders:
    (BASE_DIR / folder).mkdir(parents=True, exist_ok=True)

for filename, content in files.items():
    file_path = BASE_DIR / filename
    file_path.parent.mkdir(parents=True, exist_ok=True)

    if not file_path.exists():
        file_path.write_text(content, encoding="utf-8")

print("Tone Neuron AI structure created successfully!")