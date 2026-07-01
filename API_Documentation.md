# 🚀 API Documentation

The **Hybrid Hinglish Toxic Comment Detection API** allows developers to integrate real-time toxicity detection into their own applications without downloading or hosting the trained deep learning model.

**Base URL**

```
https://toxic-hinglish.onrender.com
```

---

# Authentication

Currently, the API is publicly accessible and does not require authentication.

> **Note:** Authentication (API keys or JWT) can be added in future releases for production use.

---

# Check API Status

Returns the current API status.

### Endpoint

```http
GET /
```

### Example Request

```bash
curl https://toxic-hinglish.onrender.com/
```

### Response

```json
{
    "message": "Hybrid Hinglish Toxic Comment Detection API",
    "status": "Running"
}
```

---

# Interactive Documentation

FastAPI automatically generates interactive documentation.

Swagger UI

```
https://toxic-hinglish.onrender.com/docs
```

OpenAPI Specification

```
https://toxic-hinglish.onrender.com/openapi.json
```

Developers can test every endpoint directly from Swagger UI.

---

# Single Comment Prediction

Predict whether a single Hinglish comment is toxic.

## Endpoint

```http
POST /predict
```

## Headers

```http
Content-Type: application/json
```

## Request Body

```json
{
    "text": "tu bahut ganda hai"
}
```

## Example Response

```json
{
    "comment": "tu bahut ganda hai",
    "prediction": "TOXIC",
    "toxicity_score": 0.9423,
    "confidence": 94.23
}
```

---

# Batch Prediction

Predict multiple comments in a single request.

This endpoint is recommended when processing datasets or large collections of comments because it reduces network overhead.

## Endpoint

```http
POST /predict/batch
```

## Headers

```http
Content-Type: application/json
```

## Request Body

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

## Example Response

```json
{
    "total_comments": 4,
    "results": [
        {
            "comment": "tu bahut ganda hai",
            "prediction": "TOXIC",
            "toxicity_score": 0.9423,
            "confidence": 94.23
        },
        {
            "comment": "thank you bhai",
            "prediction": "NON-TOXIC",
            "toxicity_score": 0.0315,
            "confidence": 96.85
        },
        {
            "comment": "awesome work",
            "prediction": "NON-TOXIC",
            "toxicity_score": 0.0182,
            "confidence": 98.18
        },
        {
            "comment": "idiot",
            "prediction": "TOXIC",
            "toxicity_score": 0.8846,
            "confidence": 88.46
        }
    ]
}
```

---

# Example Integration

## Python

```python
import requests

url = "https://toxic-hinglish.onrender.com/predict"

payload = {
    "text": "tu bahut ganda hai"
}

response = requests.post(url, json=payload)

print(response.json())
```

---

## Batch Prediction (Python)

```python
import requests

url = "https://toxic-hinglish.onrender.com/predict/batch"

payload = {
    "comments": [
        "tu bahut ganda hai",
        "thank you",
        "awesome work",
        "idiot",
        "nice bro"
    ]
}

response = requests.post(url, json=payload)

print(response.json())
```

---

## JavaScript

```javascript
fetch("https://toxic-hinglish.onrender.com/predict", {
    method: "POST",
    headers: {
        "Content-Type": "application/json"
    },
    body: JSON.stringify({
        text: "tu bahut ganda hai"
    })
})
.then(response => response.json())
.then(data => console.log(data));
```

---

## Batch Prediction (JavaScript)

```javascript
fetch("https://toxic-hinglish.onrender.com/predict/batch", {
    method: "POST",
    headers: {
        "Content-Type": "application/json"
    },
    body: JSON.stringify({
        comments: [
            "tu bahut ganda hai",
            "thank you",
            "awesome work"
        ]
    })
})
.then(response => response.json())
.then(data => console.log(data));
```

---

## cURL

### Single Prediction

```bash
curl -X POST https://toxic-hinglish.onrender.com/predict \
-H "Content-Type: application/json" \
-d "{\"text\":\"tu bahut ganda hai\"}"
```

### Batch Prediction

```bash
curl -X POST https://toxic-hinglish.onrender.com/predict/batch \
-H "Content-Type: application/json" \
-d "{\"comments\":[\"tu bahut ganda hai\",\"thank you\",\"awesome work\"]}"
```

---

# Processing a CSV Dataset

The batch endpoint can be used to classify an entire dataset.

```python
import pandas as pd
import requests

df = pd.read_csv("comments.csv")

response = requests.post(
    "https://toxic-hinglish.onrender.com/predict/batch",
    json={
        "comments": df["comment"].tolist()
    }
)

predictions = response.json()["results"]

print(predictions)
```

---

# Response Fields

| Field | Description |
|------|-------------|
| comment | Original input comment |
| prediction | Predicted class (TOXIC or NON-TOXIC) |
| toxicity_score | Model probability score |
| confidence | Prediction confidence (%) |

---

# Recommended Use Cases

The API can be integrated into:

- Social media moderation
- Discussion forums
- Chat applications
- Educational platforms
- Online communities
- Comment moderation dashboards
- AI-powered content moderation systems
- Research projects involving Hinglish text analysis

---

# Rate Limiting

No rate limiting is currently enforced. For large datasets, it is recommended to use the `/predict/batch` endpoint to minimize the number of HTTP requests.

---

# Citation

If you use this API in your research or application, please cite the corresponding project or publication.
