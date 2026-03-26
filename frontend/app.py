"""
Emotion Detection System - Production Frontend
Modular, feature-rich, and portfolio-ready.
"""

import streamlit as st
import pandas as pd
import time
from backend.main import app # This is just for context, not actually needed but shows project link
from frontend.utils import (
    check_backend_health, 
    get_prediction, 
    get_plotly_chart, 
    get_download_data, 
    get_ai_suggestion,
    get_history
)
from streamlit_mic_recorder import mic_recorder
import plotly.express as px

# --- Configuration ---
API_BASE_URL = "http://127.0.0.1:8001"
st.set_page_config(
    page_title="Emotion Detection AI", 
    layout="wide", 
    page_icon="🧠",
    initial_sidebar_state="expanded"
)

# --- Session State Initialization ---
if 'history' not in st.session_state:
    st.session_state.history = []
if 'current_text' not in st.session_state:
    st.session_state.current_text = ""

# --- Sidebar: History & Settings ---
with st.sidebar:
    st.title("⚙️ System Hub")
    
    # Health Check Indicator
    is_healthy = check_backend_health(API_BASE_URL)
    status_color = "green" if is_healthy else "red"
    st.markdown(f"**API Status:** :{status_color}[{'● Online' if is_healthy else '● Offline'}]")
    
    st.divider()
    
    # Input History
    st.subheader("📜 Input History")
    if not st.session_state.history:
        st.caption("No history yet. Start analyzing!")
    else:
        for idx, entry in enumerate(reversed(st.session_state.history)):
            if st.button(f"{entry['text'][:30]}...", key=f"hist_{idx}"):
                st.session_state.current_text = entry['text']
                st.rerun()
                
        if st.button("🗑️ Clear History"):
            st.session_state.history = []
            st.rerun()

    st.divider()
    st.info("Built with FastAPI, Streamlit, and HuggingFace Transformers.")

# --- Main UI ---
st.title("🧠 Advanced Emotion Detection System")
st.markdown("""
<style>
.main {
    background-color: #0e1117;
}
.stTextArea textarea {
    font-size: 1.2rem;
}
</style>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader("📝 Input Text or Voice")
    
    # Tabs for Text and Voice Input
    tab1, tab2 = st.tabs(["✍️ Text Input", "🎙️ Voice Input"])
    
    with tab1:
        text_input = st.text_area(
            "What's on your mind?", 
            value=st.session_state.current_text,
            placeholder="I'm feeling incredibly grateful for all the support I've received...",
            height=250,
            key="main_text_input"
        )
    
    with tab2:
        st.caption("Record your voice to transcribe and analyze emotions.")
        audio_data = mic_recorder(
            start_prompt="⏺️ Start Recording",
            stop_prompt="⏹️ Stop Recording",
            key="mic"
        )
        if audio_data:
            # Note: For production, you'd need a Speech-to-Text model here.
            # For this demo, we'll placeholder the transcription call.
            st.warning("Speech-to-Text requires an additional API/Model. This feature is a placeholder in this version.")
            # text_input = st.session_state.transcription 

    # Action Buttons
    action_cols = st.columns([2, 2])
    analyze_btn = action_cols[0].button("🚀 Analyze Emotion", use_container_width=True, type="primary", disabled=not is_healthy)
    
    if analyze_btn:
        if not text_input.strip():
            st.warning("⚠️ Please provide some input first.")
        else:
            with st.status("🛠️ Processing Engine...", expanded=True) as status:
                st.write("📡 Connecting to model...")
                time.sleep(0.5)
                st.write("🧠 Running RoBERTa inference...")
                
                result = get_prediction(API_BASE_URL, text_input)
                
                if result:
                    status.update(label="✅ Analysis Complete!", state="complete", expanded=False)
                    
                    # Store in History
                    st.session_state.history.append({
                        "text": text_input,
                        "results": result['emotions']
                    })
                    
                    # Process Results
                    emotions = result['emotions']
                    df = pd.DataFrame(list(emotions.items()), columns=['Emotion', 'Probability'])
                    df = df.sort_values(by='Probability', ascending=False)
                    
                    # Display Results in col2 (done below via session state check)
                    st.session_state.last_result = df
                    st.session_state.last_text = text_input
                    st.session_state.last_ai_suggestion = result.get('ai_suggestion', '')

with col2:
    if 'last_result' in st.session_state:
        df = st.session_state.last_result
        top_row = df.iloc[0]
        
        st.subheader("🔬 Emotion Profile")
        
        # Display Metrics
        met_cols = st.columns(3)
        for i in range(min(3, len(df))):
            row = df.iloc[i]
            with met_cols[i]:
                st.metric(label=row['Emotion'].title(), value=f"{row['Probability']:.1%}")

        # AI Suggestion (EXTENDED: Now using live backend response if available)
        if 'last_ai_suggestion' in st.session_state:
            suggestion = st.session_state.last_ai_suggestion
        else:
            # Fallback to local utility if needed
            suggestion = get_ai_suggestion(top_row['Emotion'])
        st.success(f"**AI Insight:** {suggestion}")

        # Visualization Toggle
        viz_mode = st.radio("Visualization Mode", ["Top 10 Emotions", "Full Distribution"], horizontal=True)
        plot_df = df.head(10) if viz_mode == "Top 10 Emotions" else df
        
        fig = get_plotly_chart(plot_df)
        # FIXED: Updated width parameter
        st.plotly_chart(fig, width="stretch")

        # Downloads
        st.subheader("📥 Export Results")
        dcol1, dcol2 = st.columns(2)
        
        csv_data = get_download_data(df, 'csv')
        dcol1.download_button(
            label="📄 Download CSV",
            data=csv_data,
            file_name="emotion_analysis.csv",
            mime="text/csv",
            use_container_width=True
        )
        
        json_data = get_download_data(df, 'json')
        dcol2.download_button(
            label="📦 Download JSON",
            data=json_data,
            file_name="emotion_analysis.json",
            mime="application/json",
            use_container_width=True
        )
    else:
        st.info("Input text and click 'Analyze Emotion' to see results here.")

# --- NEW SECTION: Emotion Trends Tab ---
st.divider()
trend_tab1, trend_tab2 = st.tabs(["🚀 Main Analysis", "📈 Emotion Trends"])

with trend_tab2:
    st.subheader("📈 Emotion Trends History")
    
    # Filter for history limit
    limit_val = st.selectbox("Show last:", [5, 10, 20, 50], index=1)
    
    # Fetch history data
    history_data = get_history(API_BASE_URL, limit=limit_val)
    
    if not history_data:
        st.info("No prediction history available yet. Start analyzing text to see trends!")
    else:
        # Convert to DataFrame
        trend_df = pd.DataFrame(history_data)
        trend_df['timestamp'] = pd.to_datetime(trend_df['timestamp'])
        
        # Plot Plotly Line Chart
        fig_trend = px.line(
            trend_df, 
            x='timestamp', 
            y='top_emotion', 
            markers=True,
            title=f"Emotion Journey (Last {len(trend_df)} entries)",
            labels={'timestamp': 'Time', 'top_emotion': 'Primary Emotion'},
            template="plotly_dark"
        )
        
        fig_trend.update_layout(
            hovermode='x unified',
            xaxis_title="Time of Analysis",
            yaxis_title="Detected Emotion",
            title_x=0.5
        )
        
        # FIXED: Updated width parameter
        st.plotly_chart(fig_trend, width="stretch")
        
        # History Table
        with st.expander("📝 View Raw History Log"):
            st.dataframe(trend_df[['timestamp', 'top_emotion', 'text']], use_container_width=True)

# Update Footer spacing (since we added tabs)
with trend_tab1:
    st.caption("Ready for your next emotional analysis.")

# --- Footer ---
st.divider()
st.markdown("<p style='text-align: center; color: grey;'>© 2026 Emotion Detection AI | Portfolio Project | Production Ready</p>", unsafe_allow_html=True)
