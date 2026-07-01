"""
Prediction Interface for Hinglish Toxic Comment Detection
Shell-based interface for real-time predictions
"""

import os
import sys
import numpy as np
from tensorflow.keras.preprocessing.sequence import pad_sequences

import config
import preprocessing
import model as model_module


class ToxicCommentPredictor:
    """Predictor class for toxic comment detection"""
    
    def __init__(self, model_path, tokenizer_path):
        """Initialize predictor with trained model and tokenizer"""
        
        print("Loading model and tokenizer...")
        
        # Load model
        self.model = model_module.load_model_from_file(model_path)
        
        # Load tokenizer
        self.tokenizer = preprocessing.load_tokenizer(tokenizer_path)
        
        print("Predictor ready!\n")
    
    def predict(self, comment):
        """Predict if a comment is toxic or non-toxic"""
        
        # Clean the comment
        cleaned_comment = preprocessing.clean_text(comment)
        
        if not cleaned_comment:
            return {
                'comment': comment,
                'cleaned_comment': cleaned_comment,
                'prediction': 'NON-TOXIC',
                'toxicity_score': 0.0,
                'confidence': 100.0
            }
        
        # Tokenize and pad
        sequence = self.tokenizer.texts_to_sequences([cleaned_comment])
        padded_sequence = pad_sequences(
            sequence,
            maxlen=config.MAX_SEQUENCE_LENGTH,
            padding='post',
            truncating='post'
        )
        
        # Predict
        toxicity_score = self.model.predict(padded_sequence, verbose=0)[0][0]
        
        # Determine prediction
        is_toxic = toxicity_score > 0.5
        prediction = 'TOXIC' if is_toxic else 'NON-TOXIC'
        confidence = toxicity_score * 100 if is_toxic else (1 - toxicity_score) * 100
        
        return {
            'comment': comment,
            'prediction': prediction,
            'toxicity_score': float(toxicity_score),
            'confidence': float(confidence)
        }


def print_result(result):
    """Print prediction result in a formatted way"""
    
    print("\n" + "-"*60)
    print("PREDICTION RESULT")
    print("-"*60)
    print(f"\nPrediction:       {result['prediction']}")
    print(f"Toxicity Score:   {result['toxicity_score']:.4f}")
    print(f"Confidence:       {result['confidence']:.2f}%")
    print("-"*60 + "\n")


def interactive_mode(predictor):
    """Interactive shell mode for predictions"""
    
    print("-"*60)
    print("HINGLISH TOXIC COMMENT DETECTOR - INTERACTIVE MODE")
    print("-"*60)
    print("\nEnter comments to check for toxicity.")
    print("Type 'quit' or 'exit' to stop.\n")
    
    while True:
        try:
            # Get user input
            comment = input("Enter comment: ").strip()
            
            # Check for exit commands
            if comment.lower() in ['quit', 'exit', 'q']:
                print("\nExiting. Goodbye!")
                break
            
            # Skip empty inputs
            if not comment:
                print("Please enter a comment.\n")
                continue
            
            # Make prediction
            result = predictor.predict(comment)
            
            # Print result
            print_result(result)
        
        except KeyboardInterrupt:
            print("\n\nExiting. Goodbye!")
            break
        except Exception as e:
            print(f"\nError: {e}\n")


def batch_mode(predictor, comments):
    """Batch prediction mode"""
    
    print("="*60)
    print("BATCH PREDICTION MODE")
    print("="*60)
    print(f"\nProcessing {len(comments)} comments...\n")
    
    results = []
    
    for i, comment in enumerate(comments, 1):
        result = predictor.predict(comment)
        results.append(result)
        
        print(f"[{i}/{len(comments)}] {comment[:50]}... -> {result['prediction']} ({result['toxicity_score']:.4f})")
    
    print(f"\nProcessed {len(results)} comments.\n")
    
    return results


def main():
    """Main function"""
    
    # Check if model and tokenizer exist
    if not os.path.exists(config.MODEL_SAVE_PATH):
        print(f"Error: Model not found at {config.MODEL_SAVE_PATH}")
        print("Please train the model first by running: python train.py")
        sys.exit(1)
    
    if not os.path.exists(config.TOKENIZER_PATH):
        print(f"Error: Tokenizer not found at {config.TOKENIZER_PATH}")
        print("Please train the model first by running: python train.py")
        sys.exit(1)
    
    # Initialize predictor
    predictor = ToxicCommentPredictor(config.MODEL_SAVE_PATH, config.TOKENIZER_PATH)
    
    # Check command line arguments
    if len(sys.argv) > 1:
        # Single comment prediction from command line
        comment = ' '.join(sys.argv[1:])
        result = predictor.predict(comment)
        print_result(result)
    else:
        # Interactive mode
        interactive_mode(predictor)


if __name__ == "__main__":
    main()
