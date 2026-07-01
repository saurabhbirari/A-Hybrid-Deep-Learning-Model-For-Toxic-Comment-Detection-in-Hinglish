"""
Training script for Hinglish Toxic Comment Detection Model
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    confusion_matrix, classification_report, 
    accuracy_score, precision_score, recall_score, f1_score,
    roc_curve, auc, precision_recall_curve
)
import tensorflow as tf

import config
import preprocessing
import model as model_module


def plot_training_history(history, save_dir):
    """Plot training history"""
    
    os.makedirs(save_dir, exist_ok=True)
    
    # Plot Accuracy
    plt.figure(figsize=(12, 5))
    
    plt.subplot(1, 2, 1)
    plt.plot(history.history['accuracy'], label='Training Accuracy')
    plt.plot(history.history['val_accuracy'], label='Validation Accuracy')
    plt.title('Model Accuracy')
    plt.xlabel('Epoch')
    plt.ylabel('Accuracy')
    plt.legend()
    plt.grid(True)
    
    # Plot Loss
    plt.subplot(1, 2, 2)
    plt.plot(history.history['loss'], label='Training Loss')
    plt.plot(history.history['val_loss'], label='Validation Loss')
    plt.title('Model Loss')
    plt.xlabel('Epoch')
    plt.ylabel('Loss')
    plt.legend()
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig(os.path.join(save_dir, 'training_history.png'), dpi=300, bbox_inches='tight')
    print(f"Training history plot saved to {save_dir}/training_history.png")
    plt.close()


def plot_confusion_matrix(y_true, y_pred, save_dir):
    """Plot confusion matrix"""
    
    os.makedirs(save_dir, exist_ok=True)
    
    # Calculate confusion matrix
    cm = confusion_matrix(y_true, y_pred)
    
    # Plot
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=['Non-Toxic', 'Toxic'],
                yticklabels=['Non-Toxic', 'Toxic'])
    plt.title('Confusion Matrix')
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    
    plt.tight_layout()
    plt.savefig(os.path.join(save_dir, 'confusion_matrix.png'), dpi=300, bbox_inches='tight')
    print(f"Confusion matrix saved to {save_dir}/confusion_matrix.png")
    plt.close()
    
    return cm


def plot_roc_curve(y_true, y_pred_proba, save_dir):
    """Plot ROC curve"""
    
    os.makedirs(save_dir, exist_ok=True)
    
    # Calculate ROC curve
    fpr, tpr, _ = roc_curve(y_true, y_pred_proba)
    roc_auc = auc(fpr, tpr)
    
    # Plot
    plt.figure(figsize=(8, 6))
    plt.plot(fpr, tpr, color='darkorange', lw=2, label=f'ROC curve (AUC = {roc_auc:.4f})')
    plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--', label='Random Classifier')
    plt.xlim([0.0, 1.0])
    plt.ylim([0.0, 1.05])
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('Receiver Operating Characteristic (ROC) Curve')
    plt.legend(loc="lower right")
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig(os.path.join(save_dir, 'roc_curve.png'), dpi=300, bbox_inches='tight')
    print(f"ROC curve saved to {save_dir}/roc_curve.png")
    plt.close()
    
    return roc_auc


def plot_precision_recall_curve(y_true, y_pred_proba, save_dir):
    """Plot Precision-Recall curve"""
    
    os.makedirs(save_dir, exist_ok=True)
    
    # Calculate PR curve
    precision, recall, _ = precision_recall_curve(y_true, y_pred_proba)
    pr_auc = auc(recall, precision)
    
    # Plot
    plt.figure(figsize=(8, 6))
    plt.plot(recall, precision, color='blue', lw=2, label=f'PR curve (AUC = {pr_auc:.4f})')
    plt.xlabel('Recall')
    plt.ylabel('Precision')
    plt.title('Precision-Recall Curve')
    plt.legend(loc="lower left")
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig(os.path.join(save_dir, 'precision_recall_curve.png'), dpi=300, bbox_inches='tight')
    print(f"Precision-Recall curve saved to {save_dir}/precision_recall_curve.png")
    plt.close()
    
    return pr_auc


def evaluate_model(model, X_test, y_test, save_dir):
    """Evaluate model and generate all metrics and visualizations"""
    
    print("\n" + "="*50)
    print("EVALUATING MODEL")
    print("="*50)
    
    # Predictions
    y_pred_proba = model.predict(X_test, verbose=0).flatten()
    y_pred = (y_pred_proba > 0.40).astype(int)
    
    # Calculate metrics
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    
    # Print metrics
    print("\nTest Set Metrics:")
    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1-Score:  {f1:.4f}")
    
    # Classification Report
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=['Non-Toxic', 'Toxic']))
    
    # Confusion Matrix
    print("\nGenerating Confusion Matrix...")
    cm = plot_confusion_matrix(y_test, y_pred, save_dir)
    print(f"\nConfusion Matrix:")
    print(f"TN: {cm[0][0]}, FP: {cm[0][1]}")
    print(f"FN: {cm[1][0]}, TP: {cm[1][1]}")
    
    # ROC Curve
    print("\nGenerating ROC Curve...")
    roc_auc = plot_roc_curve(y_test, y_pred_proba, save_dir)
    print(f"ROC AUC Score: {roc_auc:.4f}")
    
    # Precision-Recall Curve
    print("\nGenerating Precision-Recall Curve...")
    pr_auc = plot_precision_recall_curve(y_test, y_pred_proba, save_dir)
    print(f"PR AUC Score: {pr_auc:.4f}")
    
    print("\n" + "="*50)
    print("EVALUATION COMPLETE")
    print("="*50)
    
    return {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1_score': f1,
        'roc_auc': roc_auc,
        'pr_auc': pr_auc
    }


def main():
    """Main training function"""
    
    print("="*50)
    print("HINGLISH TOXIC COMMENT DETECTION MODEL")
    print("="*50)
    
    # Set random seeds for reproducibility
    np.random.seed(config.RANDOM_STATE)
    tf.random.set_seed(config.RANDOM_STATE)
    
    # Load data
    comments, labels = preprocessing.prepare_data(
        config.CSV_PATH,
        comment_column='comment',
        label_column='label'
    )
    
    # Load FastText model
    fasttext_model = preprocessing.load_fasttext_model(config.FASTTEXT_PATH)
    
    # Tokenize and pad
    X, tokenizer = preprocessing.tokenize_and_pad(
        comments,
        vocab_size=config.VOCAB_SIZE,
        max_length=config.MAX_SEQUENCE_LENGTH
    )
    
    y = labels
    
    # Split data
    print("\nSplitting data...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=config.TEST_SIZE,
        random_state=config.RANDOM_STATE,
        stratify=y
    )
    
    print(f"Training samples: {len(X_train)}")
    print(f"Testing samples: {len(X_test)}")

    # Calculate class weights for balanced training
    from sklearn.utils.class_weight import compute_class_weight
    class_weights_array = compute_class_weight(
    class_weight='balanced',
    classes=np.unique(y_train),
    y=y_train
    )
    class_weights = {0: class_weights_array[0], 1: class_weights_array[1]}
    print(f"\nClass weights: {class_weights}")
    
    # Create embedding matrix
    embedding_matrix = preprocessing.create_embedding_matrix(
        tokenizer,
        fasttext_model,
        config.VOCAB_SIZE,
        config.EMBEDDING_DIM
    )
    
    # Build model
    model = model_module.build_model(
        embedding_matrix,
        config.VOCAB_SIZE,
        config.EMBEDDING_DIM,
        config.MAX_SEQUENCE_LENGTH
    )
    
    # Create callbacks
    early_stopping = tf.keras.callbacks.EarlyStopping(
        monitor='val_accuracy',
        patience=7,
        restore_best_weights=True,
        mode='max',
        verbose=1
    )
    
    reduce_lr = tf.keras.callbacks.ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.5,
        patience=3,
        min_lr=1e-7,
        verbose=1
    )
    
    # Train model
    print("\n" + "="*50)
    print("STARTING TRAINING")
    print("="*50)
    
    history = model.fit(
        X_train, y_train,
        batch_size=config.BATCH_SIZE,
        epochs=config.EPOCHS,
        validation_split=config.VALIDATION_SPLIT,
        class_weight=class_weights,
        callbacks=[early_stopping, reduce_lr],
        verbose=1
    )
    
    print("\n" + "="*50)
    print("TRAINING COMPLETE")
    print("="*50)
    
    # Plot training history
    print("\nGenerating training plots...")
    plot_training_history(history, config.PLOTS_DIR)
    
    # Evaluate model
    metrics = evaluate_model(model, X_test, y_test, config.PLOTS_DIR)
    
    # Save model and tokenizer
    print("\nSaving model and tokenizer...")
    os.makedirs(os.path.dirname(config.MODEL_SAVE_PATH), exist_ok=True)
    model_module.save_model(model, config.MODEL_SAVE_PATH)
    preprocessing.save_tokenizer(tokenizer, config.TOKENIZER_PATH)
    
    print("\n" + "="*50)
    print("ALL DONE!")
    print("="*50)
    print(f"\nModel saved to: {config.MODEL_SAVE_PATH}")
    print(f"Tokenizer saved to: {config.TOKENIZER_PATH}")
    print(f"Plots saved to: {config.PLOTS_DIR}")
    
    return model, tokenizer, metrics


if __name__ == "__main__":
    main()
