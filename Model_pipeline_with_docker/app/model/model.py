"""
Model Service Module

Handles model loading, preprocessing, and prediction.
"""

import pickle
import re
from pathlib import Path
from typing import List


__version__ = "0.1.0"

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / f"trained_pipeline-{__version__}.pkl"


class ModelService:
    """Service class for ML model inference."""

    def __init__(self) -> None:
        self.model = self._load_model()
        self.classes = self._load_classes()

    def _load_model(self):
        """Load trained model from disk."""
        try:
            with open(MODEL_PATH, "rb") as f:
                return pickle.load(f)
        except FileNotFoundError:
            raise FileNotFoundError(f"Model not found at {MODEL_PATH}")
        except Exception as e:
            raise RuntimeError(f"Failed to load model: {e}")

    def _load_classes(self) -> List[str]:
        """Return class labels."""
        return [
            "Arabic",
            "Danish",
            "Dutch",
            "English",
            "French",
            "German",
            "Greek",
            "Hindi",
            "Italian",
            "Kannada",
            "Malayalam",
            "Portuguese",  # fixed
            "Russian",
            "Spanish",
            "Swedish",     # fixed
            "Tamil",
            "Turkish",
        ]

    def _preprocess(self, text: str) -> str:
        """Clean and normalize input text."""
        text = re.sub(r"[!@#$(),\n\"%^*?\:;~`0-9]", " ", text)
        text = re.sub(r"\[|\]", " ", text)
        return text.lower().strip()

    def predict(self, text: str) -> str:
        """
        Predict language for given text.

        Args:
            text (str): Input text

        Returns:
            str: Predicted language
        """
        if not text:
            raise ValueError("Input text cannot be empty")

        processed_text = self._preprocess(text)
        prediction = self.model.predict([processed_text])[0]

        return self.classes[prediction]


# Singleton instance (best practice)
model_service = ModelService()