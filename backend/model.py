"""
Emotion Detection Model Handler
Implements a Singleton pattern to ensure the model is loaded only once.
"""

from transformers import pipeline
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EmotionModel:
    _instance = None
    _classifier = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(EmotionModel, cls).__new__(cls)
            cls._instance._load_model()
        return cls._instance

    def _load_model(self):
        """Load the HuggingFace model once."""
        model_name = "SamLowe/roberta-base-go_emotions"
        logger.info(f"Loading emotion detection model: {model_name}")
        try:
            self._classifier = pipeline(
                "text-classification", 
                model=model_name, 
                top_k=None
            )
            logger.info("Model loaded successfully.")
        except Exception as e:
            logger.error(f"Failed to load model: {str(e)}")
            raise RuntimeError(f"Could not initialize model: {str(e)}")

    def predict(self, text: str):
        """Perform prediction on the given text."""
        if not self._classifier:
            raise RuntimeError("Model not loaded.")
        return self._classifier(text)[0]

# Global instance for easy access
emotion_model = EmotionModel()
