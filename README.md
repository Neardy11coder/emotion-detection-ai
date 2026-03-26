# 🧠 Advanced Emotion Detection System

A production-ready, portfolio-grade AI application that detects multiple emotions from text with intensity scores, provides AI-driven suggestions, and tracks emotional trends over time.

![App Snapshot](https://raw.githubusercontent.com/username/repo/main/docs/screenshot.png) *(Replace with your actual hosted image)*

## 🚀 Features

- **Multi-Label Emotion Detection**: Powered by a RoBERTa-base model trained on the GoEmotions dataset.
- **AI Suggestion Engine**: Context-aware advice based on detected emotions (e.g., calming tips for anger, encouraging words for joy).
- **Emotion Trends Dashboard**: Visualizes your "Emotional Journey" using interactive Plotly line charts.
- **Voice Integration**: Ready-to-extend microphone support for spoken emotion analysis.
- **Data Export**: Export results as professional CSV or JSON reports.
- **Production Architecture**: Modular FastAPI backend with a singleton model loader for high performance.

## 🛠️ Tech Stack

- **Backend**: FastAPI (Python 3.13+)
- **Frontend**: Streamlit
- **AI Model**: HuggingFace Transformers (`SamLowe/roberta-base-go_emotions`)
- **Data Visualization**: Plotly
- **Environment**: python-dotenv, Pydantic

## 📥 Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/emotion-detector.git
   cd emotion-detector
   ```

2. **Create a Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 🏃 Running the Application

This project requires both the backend and frontend to be running simultaneously.

### Step 1: Start the Backend (FastAPI)
```bash
uvicorn backend.main:app --reload --port 8001
```
- API Documentation: [http://127.0.0.1:8001/docs](http://127.0.0.1:8001/docs)

### Step 2: Start the Frontend (Streamlit)
```bash
python -m streamlit run frontend/app.py
```
- Local URL: [http://localhost:8501](http://localhost:8501)

## 📁 Project Structure

```text
emotion-detector/
├── backend/
│   ├── main.py          # FastAPI entry point
│   ├── model.py         # Singleton Model loading logic
│   ├── routes.py        # API endpoints and trend history
│   └── utils.py         # AI Suggestion engine logic
├── frontend/
│   ├── app.py           # Streamlit UI & logic
│   └── utils.py         # API calls and chart generating helpers
├── requirements.txt     # Production dependencies
└── README.md            # Documentation
```

## 🔮 Future Improvements

- [ ] Implement live Speech-to-Text (Whisper/AssemblyAI)
- [ ] Add user authentication and database persistence (PostgreSQL/Supabase)
- [ ] Containerize with Docker for easier deployment
- [ ] Add multi-language support for emotion detection

## 👤 Author

**[Your Name Here]**
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your Profile](https://linkedin.com/in/yourprofile)

---
*Built with ❤️ using AI & Python*
