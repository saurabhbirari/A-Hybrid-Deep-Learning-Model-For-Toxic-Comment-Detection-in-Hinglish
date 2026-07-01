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

## Author

**Saurabh Birari**

M.Tech Project – Hybrid Deep Learning Model for Toxic Comment Detection in Hinglish