# Hinglish Toxic Comment Detection System

A hybrid deep learning model for detecting toxic comments in Hinglish (Hindi-English code-mixed text).

## Model Architecture

```
Input (100 tokens)
 ↓
Embedding Layer (HingFT, 300-dimensional)
 ↓
Multi-Scale CNN (kernels: 3, 5, 7 with 64 filters each)
 ↓
BiLSTM (64 units) + Attention
 ↓
BiGRU (64 units) + Attention
 ↓
Concatenation
 ↓
Dense(128, ReLU) + Dropout(0.5)
 ↓
Sigmoid Output (Toxic/Non-Toxic)
```

## Features

- **Pre-trained Embeddings**: Uses HingFT (FastText) embeddings for Hinglish
- **Multi-Scale CNN**: Captures local n-gram patterns (3, 5, 7-gram)
- **Bidirectional RNNs**: BiLSTM and BipytGRU for contextual understanding
- **Attention Mechanism**: Focuses on important tokens
- **Comprehensive Evaluation**: Confusion matrix, ROC curve, PR curve
- **Interactive Shell Interface**: Real-time prediction interface

## Requirements

- Python 3.12.6
- TensorFlow 2.15.0
- FastText embeddings (HingFT.bin file)
- Dataset in CSV format

## Setup Instructions

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Update File Paths

Edit `config.py` and update the following paths:
- `FASTTEXT_PATH`: Path to your HingFT .bin file
- `CSV_PATH`: Path to your dataset CSV file

### 5. Verify Dataset Format

Your CSV should have:
- A column with comments (will auto-detect 'comment', 'text', etc.)
- A column with labels (will auto-detect 'label', 'toxic', etc.)
- Labels: 1 for Toxic, 0 for Non-Toxic

## Usage

### Training the Model

```bash
python train.py
```

This will:
- Load and preprocess the data
- Create embedding matrix from HingFT
- Build and train the model
- Generate evaluation metrics
- Save confusion matrix, ROC curve, and PR curve plots
- Save the trained model and tokenizer

**Output:**
- Model: `./saved_model/hinglish_toxic_model.h5`
- Tokenizer: `./saved_model/tokenizer.pkl`
- Plots: `./plots/`

### Making Predictions

#### Interactive Mode (Recommended)

```bash
python predict.py
```

This opens an interactive shell where you can enter comments one at a time.

**Example:**
```
Enter comment: Tu bahut ganda hai yaar
```

**Output:**
```
==============================================================
PREDICTION RESULT
==============================================================

Original Comment: Tu bahut ganda hai yaar
Cleaned Comment:  tu bahut ganda hai yaar

Prediction:       TOXIC
Toxicity Score:   0.8523
Confidence:       85.23%
==============================================================
```

#### Single Comment Prediction

```bash
python predict.py "Your comment here"
```

**Example:**
```bash
python predict.py "Kya baat hai! Awesome work bro"
```

#### Exiting Interactive Mode

Type `quit`, `exit`, or `q` to exit, or press `Ctrl+C`.

## Project Structure

```
├── config.py              # Configuration and hyperparameters
├── preprocessing.py       # Data preprocessing utilities
├── model.py              # Model architecture definition
├── train.py              # Training script
├── predict.py            # Prediction interface
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── saved_model/         # Saved model and tokenizer (after training)
│   ├── hinglish_toxic_model.h5
│   └── tokenizer.pkl
└── plots/               # Evaluation plots (after training)
    ├── training_history.png
    ├── confusion_matrix.png
    ├── roc_curve.png
    └── precision_recall_curve.png
```

## Model Configuration

All hyperparameters can be adjusted in `config.py`:

- **Vocabulary Size**: 25,000
- **Sequence Length**: 100 tokens
- **Embedding Dimension**: 300 (HingFT)
- **CNN Filters**: 64 per kernel
- **CNN Kernels**: 3, 5, 7
- **LSTM/GRU Units**: 64
- **Dense Units**: 128
- **Dropout Rate**: 0.5
- **Batch Size**: 128
- **Epochs**: 20
- **Learning Rate**: 0.001

## Evaluation Metrics

The model provides:
- **Accuracy**: Overall classification accuracy
- **Precision**: Ratio of true positives to predicted positives
- **Recall**: Ratio of true positives to actual positives
- **F1-Score**: Harmonic mean of precision and recall
- **Confusion Matrix**: Visual representation of predictions
- **ROC Curve**: True Positive Rate vs False Positive Rate
- **PR Curve**: Precision vs Recall curve

## Troubleshooting

### Issue: Module not found
**Solution**: Make sure you've activated the virtual environment and installed requirements.txt

### Issue: File not found error
**Solution**: Check that file paths in config.py are correct and point to your actual files.

### Issue: Out of memory error
**Solution**: Reduce BATCH_SIZE in config.py (try 64 or 32).

### Issue: Model not found when predicting
**Solution**: Train the model first using `python train.py`.

## Tips for Best Results

1. **Data Quality**: Clean your dataset before training
2. **Balanced Dataset**: Ensure similar numbers of toxic and non-toxic samples
3. **Epochs**: Monitor validation loss; use early stopping (already implemented)
4. **Embeddings**: Ensure HingFT embeddings file is valid and complete

## Example Comments for Testing

**Non-Toxic:**
- "Kya baat hai! Awesome work bro"
- "Thank you so much yaar"
- "Acha hai ye movie"

**Toxic:**
- "Tu bahut ganda hai"
- "Chup kar bekaar insaan"
- "Tere jaise log problem hain"

## Notes

- The model is trained specifically for Hinglish (Hindi-English code-mixed) text
- Preprocessing removes emojis, URLs, and extra whitespace
- Model uses frozen HingFT embeddings (not fine-tuned during training)
- Attention mechanism helps identify key toxic words/phrases

## Support

For issues or questions:
1. Check the troubleshooting section
2. Verify all file paths in config.py
3. Ensure dataset format is correct (CSV with comment and label columns)
