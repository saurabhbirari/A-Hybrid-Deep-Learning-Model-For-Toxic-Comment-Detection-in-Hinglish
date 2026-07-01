from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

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

class BatchComment(BaseModel):
    comments: List[str]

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

@app.post("/predict/batch")
def predict_batch(data: BatchComment):

    results = []

    for comment in data.comments:

        result = predictor.predict(comment)

        results.append(result)

    return {
        "total_comments": len(results),
        "results": results
    }