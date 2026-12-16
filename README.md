# A Hybrid Deep Learning Model for Toxic Comment Detection in Hinglish

An M.Tech dissertation project that detects toxic comments in Hinglish (Hindi-English code-mixed text) using a hybrid deep learning architecture and provides real-time predictions through a FastAPI-based web application.

## Features

- Hybrid CNN + BiLSTM + BiGRU + Dual Attention architecture
- HingFT-based word embeddings
- FastAPI REST API
- Interactive web interface
- Real-time toxic/non-toxic prediction
- Confidence score and toxicity probability

## Model Architecture

```
Input
   ↓
Embedding Layer (HingFT)
   ↓
Multi-Scale CNN
   ↓
BiLSTM + Attention
   ↓
BiGRU + Attention
   ↓
Dense Layer
   ↓
Sigmoid Output
```

## Tech Stack

- Python
- TensorFlow / Keras
- FastAPI
- HTML
- CSS
- JavaScript
- Bootstrap

## Project Structure

```
.
├── app.py
├── config.py
├── model.py
├── predict.py
├── preprocessing.py
├── train.py
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── saved_model/
│   ├── hinglish_toxic_model.h5
│   └── tokenizer.pkl
└── requirements.txt
```

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the API:

```bash
uvicorn app:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

to test the API.

## Web Interface

Open the frontend using Live Server and interact with the model through the browser.

## 🚀 How to Use the API

The Hinglish Toxic Comment Detection API allows developers to classify social media comments as **Toxic** or **Non-Toxic** using a trained hybrid deep learning model.

### 1. Access the API

- **Base URL:** https://toxic-hinglish.onrender.com
- **Swagger Documentation:** https://toxic-hinglish.onrender.com/docs

Visit the Swagger documentation to explore and test all available endpoints interactively.

### 2. Single Comment Prediction

Use the `POST /predict` endpoint to classify an individual comment.

**Request URL:**
```text
https://toxic-hinglish.onrender.com/predict
```

**Request Body:**
```json
{
  "text": "tu bahut ganda hai"
}
```

**Python Example:**
```python
import requests

url = "https://toxic-hinglish.onrender.com/predict"

payload = {
    "text": "tu bahut ganda hai"
}

response = requests.post(url, json=payload)

print(response.json())
```

### 3. Batch Comment Prediction

Use the `POST /predict/batch` endpoint to classify multiple comments in a single request.

**Request URL:**
```text
https://toxic-hinglish.onrender.com/predict/batch
```

**Request Body:**
```json
{
  "comments": [
    "tu bahut ganda hai",
    "thank you bhai",
    "awesome work",
    "idiot"
  ]
}
```

**Python Example:**
```python
import requests

url = "https://toxic-hinglish.onrender.com/predict/batch"

payload = {
    "comments": [
        "tu bahut ganda hai",
        "thank you bhai",
        "awesome work",
        "idiot"
    ]
}

response = requests.post(url, json=payload)

print(response.json())
```

### 4. API Response

The API returns the predicted toxicity label along with the toxicity score and confidence.

Example response:

```json
{
  "comment": "tu bahut ganda hai",
  "prediction": "TOXIC",
  "toxicity_score": 0.9423,
  "confidence": 94.23
}
```

*Note: This is an illustrative response. Actual predictions and confidence scores depend on the input.*

### 5. Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome page |
| GET | `/docs` | Interactive API documentation |
| GET | `/openapi.json` | OpenAPI specification |
| POST | `/predict` | Single comment classification |
| POST | `/predict/batch` | Multiple comment classification |

### 6. Requirements

To use the API through Python, install the Requests library:

```bash
pip install requests
```

No local model installation or downloading of embedding files is required to make API requests. The prediction is performed by the deployed backend.

**Try the API:** [Open Interactive Swagger Documentation](https://toxic-hinglish.onrender.com/docs)


## Author

**Saurabh Birari**

M.Tech Project – Hybrid Deep Learning Model for Toxic Comment Detection in Hinglish
