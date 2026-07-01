"""
Preprocessing utilities for Hinglish comments
"""

import re
import emoji
import pandas as pd
import numpy as np
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
import pickle
import config


def remove_emojis(text):
    """Remove emojis from text"""
    return emoji.replace_emoji(text, replace='')


def clean_text(text):
    """Clean and preprocess Hinglish text"""
    if pd.isna(text):
        return ""
    
    # Convert to string
    text = str(text)
    
    # Remove emojis
    text = remove_emojis(text)
    
    # Remove URLs
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    
    # Remove email addresses
    text = re.sub(r'\S+@\S+', '', text)
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    
    # Convert to lowercase
    text = text.lower()
    
    return text


def load_fasttext_model(path):
    import fasttext
    """Load FastText model"""
    print(f"Loading FastText model from {path}...")
    model = fasttext.load_model(path)
    print("FastText model loaded successfully!")
    return model


def create_embedding_matrix(tokenizer, fasttext_model, vocab_size, embedding_dim):
    """Create embedding matrix from FastText model"""
    print("Creating embedding matrix...")
    
    word_index = tokenizer.word_index
    embedding_matrix = np.zeros((vocab_size, embedding_dim))
    
    for word, i in word_index.items():
        if i >= vocab_size:
            continue
        try:
            embedding_vector = fasttext_model.get_word_vector(word)
            embedding_matrix[i] = embedding_vector
        except:
            # Word not found, use random initialization
            embedding_matrix[i] = np.random.normal(0, 0.1, embedding_dim)
    
    print("Embedding matrix created successfully!")
    return embedding_matrix


def prepare_data(csv_path, comment_column='comment', label_column='label'):
    """Load and prepare data from CSV"""
    print(f"Loading data from {csv_path}...")
    
    # Load CSV
    df = pd.read_csv(csv_path)
    
    # Automatically detect columns if not found
    if comment_column not in df.columns:
        # Try to find comment column
        possible_comment_cols = [col for col in df.columns if 'comment' in col.lower() or 'text' in col.lower()]
        if possible_comment_cols:
            comment_column = possible_comment_cols[0]
        else:
            comment_column = df.columns[0]
        print(f"Using '{comment_column}' as comment column")
    
    if label_column not in df.columns:
        # Try to find label column
        possible_label_cols = [col for col in df.columns if 'label' in col.lower() or 'toxic' in col.lower()]
        if possible_label_cols:
            label_column = possible_label_cols[0]
        else:
            label_column = df.columns[1]
        print(f"Using '{label_column}' as label column")
    
    # Clean comments
    print("Cleaning comments...")
    df['cleaned_comment'] = df[comment_column].apply(clean_text)
    
    # Remove empty comments
    df = df[df['cleaned_comment'].str.len() > 0]
    
    comments = df['cleaned_comment'].values
    labels = df[label_column].values
    
    print(f"Data loaded: {len(comments)} comments")
    print(f"Toxic: {sum(labels)}, Non-toxic: {len(labels) - sum(labels)}")
    
    return comments, labels


def tokenize_and_pad(comments, vocab_size=None, max_length=None, tokenizer=None):
    """Tokenize and pad sequences"""
    
    if tokenizer is None:
        print("Creating tokenizer...")
        tokenizer = Tokenizer(num_words=vocab_size, oov_token='<OOV>')
        tokenizer.fit_on_texts(comments)
        print(f"Tokenizer created with vocabulary size: {len(tokenizer.word_index)}")
    
    # Convert to sequences
    sequences = tokenizer.texts_to_sequences(comments)
    
    # Pad sequences
    padded_sequences = pad_sequences(sequences, maxlen=max_length, padding='post', truncating='post')
    
    print(f"Sequences padded to length: {max_length}")
    
    return padded_sequences, tokenizer


def save_tokenizer(tokenizer, path):
    """Save tokenizer to file"""
    with open(path, 'wb') as f:
        pickle.dump(tokenizer, f)
    print(f"Tokenizer saved to {path}")


def load_tokenizer(path):
    """Load tokenizer from file"""
    with open(path, 'rb') as f:
        tokenizer = pickle.load(f)
    print(f"Tokenizer loaded from {path}")
    return tokenizer
