"""
Utilities for the Emotion Detection Frontend
"""

import requests
import pandas as pd
import plotly.express as px
import streamlit as st
import io

def check_backend_health(url):
    """Check if the backend API is online."""
    try:
        response = requests.get(f"{url}/health", timeout=2)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False

def get_prediction(url, text):
    """Call the backend API for emotion prediction."""
    try:
        response = requests.post(
            f"{url}/predict", 
            json={"text": text}, 
            timeout=10
        )
        if response.status_code == 200:
            return response.json()
        return None
    except requests.exceptions.RequestException as e:
        st.error(f"🔌 API Connection Error: {str(e)}")
        return None

def get_history(url, limit=20):
    """Fetch the history of detected emotions from the backend."""
    try:
        response = requests.get(f"{url}/history?limit={limit}", timeout=5)
        if response.status_code == 200:
            return response.json()
        return []
    except requests.exceptions.RequestException:
        return []

def get_plotly_chart(df):
    """Generate an enhanced Plotly bar chart."""
    df_sorted = df.sort_values(by='Probability', ascending=False)
    
    # Dynamic coloring based on intensity
    fig = px.bar(
        df_sorted, 
        x='Probability', 
        y='Emotion', 
        orientation='h',
        color='Probability',
        color_continuous_scale='Viridis',
        labels={'Probability': 'Confidence Score'},
        hover_data={'Emotion': True, 'Probability': ':.2%'},
        height=600,
        title='Emotion Distribution analysis' # FIXED: Added title
    )
    
    fig.update_layout(
        yaxis={'categoryorder':'total ascending'},
        title_font_size=20,
        margin=dict(l=20, r=20, t=40, b=20)
    )
    return fig

def get_download_data(df, format='csv'):
    """Format data for download."""
    if format == 'csv':
        return df.to_csv(index=False).encode('utf-8')
    elif format == 'json':
        return df.to_json(orient='records').encode('utf-8')
    return None

def get_ai_suggestion(top_emotion):
    """Provide helpful suggestions based on the primary detected emotion."""
    suggestions = {
        "joy": "Spread the positivity! Use this energy to tackle your most creative tasks. 😊",
        "love": "Reach out to someone special today. Connection is powerful. ❤️",
        "surprise": "Embrace the unexpected! New opportunities often come in surprises. ✨",
        "fear": "Take deep breaths. Remember, courage isn't the absence of fear, but acting despite it. 🌬️",
        "anger": "Try a short walk or some mindful breathing before responding. 🧘",
        "sadness": "It's okay to feel this way. Consider talking to a friend or taking a break. 🍵",
        "neutral": "A steady mind is a strong mind. Use this balance to plan your next move. ⚖️",
        "nervousness": "High energy can be channeled into focus. You've got this! 💪",
        "optimism": "Keep looking forward! Your positive outlook is your superpower. 🚀"
    }
    return suggestions.get(top_emotion.lower(), "Continue being mindful of your emotional state. Every feeling is valid. 💡")
