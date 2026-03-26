"""
AI Suggestion Engine for Emotion Detection
"""

def generate_ai_suggestion(emotions_dict):
    """
    Identify the top emotion and return an intelligent suggestion.
    """
    if not emotions_dict:
        return {"top_emotion": "None", "suggestion": "No emotions detected."}
    
    # Find the emotion with the highest score
    top_emotion = max(emotions_dict, key=emotions_dict.get)
    
    # Suggestion logic based on the top emotion
    suggestions = {
        "sadness": "It's okay to feel this way. Try talking to a friend or taking a gentle break. 🍵",
        "joy": "Fantastic energy! Use this positivity to tackle your creative goals or share a smile. 😊",
        "love": "Spread the warmth! Connection is powerful—reach out to someone special today. ❤️",
        "anger": "Take a deep breath. A short walk or a few moments of mindfulness can help clear your mind. 🧘",
        "fear": "You're safe. Remember, courage is not the absence of fear, but the strength to move forward. 🌬️",
        "neutral": "A moment of calm is a great time for reflection or planning your next exciting move. ⚖️",
        "surprise": "Embrace the unexpected! New experiences often lead to the most growth. ✨",
        "nervousness": "Channel that energy into focus. You've prepared for this, and you've got it! 💪",
        "optimism": "Your positive outlook is a superpower. Keep looking forward! 🚀",
        "disappointment": "It's tough when things don't go as planned. Take a moment to reset and try again. 🔄"
    }
    
    # Default fallback suggestion
    suggestion = suggestions.get(top_emotion.lower(), "Continue being mindful of your feelings. Every emotion is a guide. 💡")
    
    return {
        "top_emotion": top_emotion,
        "suggestion": suggestion
    }
