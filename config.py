"""
Configuration file for Hinglish Toxic Comment Detection Model
"""

# File Paths
FASTTEXT_PATH = 'C:/Users/asus1/Desktop/project/required/HingFT_script_mixed.bin'
CSV_PATH = 'C:/Users/asus1/Desktop/project/required/Final_Dataset.csv'
MODEL_SAVE_PATH = './saved_model/hinglish_toxic_model.h5'
TOKENIZER_PATH = './saved_model/tokenizer.pkl'
PLOTS_DIR = './plots/'

# Data Configuration
VOCAB_SIZE = 22000
MAX_SEQUENCE_LENGTH = 120
EMBEDDING_DIM = 300  # HingFT embedding dimension
TEST_SIZE = 0.2
RANDOM_STATE = 42

# Model Architecture
CNN_FILTERS = 64
CNN_KERNEL_SIZES = [2,3,5]
LSTM_UNITS = 64
GRU_UNITS = 64
DENSE_UNITS = 128
DROPOUT_RATE = 0.35

# Training Configuration
BATCH_SIZE = 64
EPOCHS = 12
LEARNING_RATE = 0.0010
VALIDATION_SPLIT = 0.2

# Labels
TOXIC_LABEL = 1
NON_TOXIC_LABEL = 0
