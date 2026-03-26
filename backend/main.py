"""
FastAPI Entry Point
"""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from backend.routes import router
import time
import logging

# Setup application
app = FastAPI(
    title="Emotion Detection System",
    description="Production-ready API for multi-label emotion analysis.",
    version="2.0.0"
)

# CORS configuration for Streamlit frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request logging middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    duration = time.time() - start_time
    logging.info(f"Method: {request.method} | Path: {request.url.path} | Duration: {duration:.4f}s | Status: {response.status_code}")
    return response

# Include routes
app.include_router(router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Emotion Detection API. Use /predict for analysis or /health for status."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="127.0.0.1", port=8000, reload=True)
