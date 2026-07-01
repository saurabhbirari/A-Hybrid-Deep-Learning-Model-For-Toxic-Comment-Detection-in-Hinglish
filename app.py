from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

import config
from predict import ToxicCommentPredictor

print("Loading model...")

predictor = ToxicCommentPredictor(
    config.MODEL_SAVE_PATH,
    config.TOKENIZER_PATH
)

print("Model loaded successfully!")

app = FastAPI(
    title="Hybrid Hinglish Toxic Comment Detection API",
    version="1.0"
)

# Allow frontend to access API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Comment(BaseModel):
    text: str


@app.get("/")
def home():
    return {
        "message": "Hybrid Hinglish Toxic Comment Detection API",
        "status": "Running"
    }


@app.post("/predict")
def predict(comment: Comment):

    result = predictor.predict(comment.text)

    return result