"""
API Routes for Emotion Detection
"""

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from backend.model import emotion_model
from backend.utils import generate_ai_suggestion
from datetime import datetime
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

# MODIFIED CODE: In-memory storage for tracking trends
emotion_history = []

class TextRequest(BaseModel):
    text: str

@router.get("/health")
def health_check():
    """Endpoint for system health monitoring."""
    return {"status": "ok", "model_loaded": emotion_model._classifier is not None}

# NEW CODE: Endpoint to fetch emotion trends history
@router.get("/history")
def get_history(limit: int = Query(20, description="Limit the number of results")):
    """
    Retrieve the history of detected emotions for trend analysis.
    """
    return emotion_history[-limit:]

@router.post("/predict")
def predict_emotion(request: TextRequest):
    """
    Predict emotions from input text.
    Returns all emotion labels, probability scores, and an AI suggestion.
    """
    input_text = request.text.strip()
    
    if not input_text:
        logger.warning("Received empty text for prediction.")
        raise HTTPException(status_code=400, detail="Input text cannot be empty.")
    
    try:
        display_text = str(input_text)[:50]
        logger.info(f"Processing prediction request: {display_text}...")
        results = emotion_model.predict(input_text)
        
        # Format results into a clean dictionary
        emotion_scores = {res['label']: res['score'] for res in results}
        
        # NEW CODE: Generate AI Suggestion based on top emotion
        ai_meta = generate_ai_suggestion(emotion_scores)
        top_emotion = ai_meta['top_emotion']
        suggestion = ai_meta['suggestion']
        
        # NEW CODE: Update history for tracking
        entry = {
            "text": input_text,
            "top_emotion": top_emotion,
            "timestamp": datetime.now().isoformat()
        }
        emotion_history.append(entry)
        
        # Return results, extending the response with AI suggestions
        return {
            "text": input_text,
            "emotions": emotion_scores,
            "count": len(emotion_scores),
            "ai_suggestion": suggestion, # NEW: Suggestion for the user
            "top_emotion": top_emotion     # NEW: Convenience key for top emotion
        }
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error during prediction.")
