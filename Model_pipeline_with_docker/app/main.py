"""
FastAPI Application for Language Detection

Provides endpoints for health check and prediction.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.model.model import model_service
from app.model.model import __version__ as model_version


app = FastAPI(
    title="Language Detection API",
    description="API for detecting language from text using ML model",
    version=model_version,
)


class TextIn(BaseModel):
    text: str = Field(..., min_length=1, max_length=1000)


class PredictionOut(BaseModel):
    language: str


@app.get("/")
def health_check():
    """Health check endpoint."""
    return {"status": "OK", "model_version": model_version}


@app.post("/predict", response_model=PredictionOut)
def predict(payload: TextIn):
    """
    Predict language from input text.
    """
    try:
        language = model_service.predict(payload.text)
        return {"language": language}

    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )