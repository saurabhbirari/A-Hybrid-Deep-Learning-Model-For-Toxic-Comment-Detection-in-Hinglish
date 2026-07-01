"""
Hybrid Deep Learning Model for Toxic Comment Detection
Architecture: Multi-Scale CNN -> BiLSTM + Attention -> BiGRU + Attention -> Dense
"""

import tensorflow as tf
from tensorflow.keras.models import Model
from tensorflow.keras.layers import (
    Input, Embedding, Conv1D, MaxPooling1D, Concatenate,
    Bidirectional, LSTM, GRU, Dense, Dropout, GlobalMaxPooling1D,
    Layer, Multiply, Permute, RepeatVector, Lambda
)
from tensorflow.keras.optimizers import Adam
import config


class AttentionLayer(Layer):
    """Custom Attention Layer"""
    
    def __init__(self, **kwargs):
        super(AttentionLayer, self).__init__(**kwargs)
    
    def build(self, input_shape):
        self.W = self.add_weight(
            name='attention_weight',
            shape=(input_shape[-1], input_shape[-1]),
            initializer='glorot_uniform',
            trainable=True
        )
        self.b = self.add_weight(
            name='attention_bias',
            shape=(input_shape[-1],),
            initializer='zeros',
            trainable=True
        )
        super(AttentionLayer, self).build(input_shape)
    
    def call(self, x):
        # Calculate attention scores
        e = tf.keras.backend.tanh(tf.keras.backend.dot(x, self.W) + self.b)
        a = tf.keras.backend.softmax(e, axis=1)
        output = x * a
        return tf.keras.backend.sum(output, axis=1)
    
    def compute_output_shape(self, input_shape):
        return (input_shape[0], input_shape[-1])


def build_model(embedding_matrix, vocab_size, embedding_dim, max_length):
    """
    Build the hybrid model architecture - OPTIMIZED VERSION
    """
    
    print("Building model architecture...")
    
    # Input Layer
    input_layer = Input(shape=(max_length,), name='input')
    
    # Embedding Layer (using pre-trained HingFT embeddings)
    embedding_layer = Embedding(
        input_dim=vocab_size,
        output_dim=embedding_dim,
        weights=[embedding_matrix],
        input_length=max_length,
        trainable=True,  # Fine-tune embeddings
        name='embedding'
    )(input_layer)
    
    # Light Spatial Dropout
    from tensorflow.keras.layers import SpatialDropout1D
    embedding_layer = SpatialDropout1D(0.1)(embedding_layer)
    
    # Multi-Scale CNN Layer (3, 5, 7 kernels)
    conv_outputs = []
    for kernel_size in config.CNN_KERNEL_SIZES:
        conv = Conv1D(
            filters=config.CNN_FILTERS,
            kernel_size=kernel_size,
            activation='relu',
            padding='same',
            kernel_regularizer=tf.keras.regularizers.l2(0.001),
            name=f'conv_{kernel_size}'
        )(embedding_layer)
        conv = MaxPooling1D(pool_size=2)(conv)
        conv_outputs.append(conv)
    
    # Concatenate multi-scale CNN outputs
    if len(conv_outputs) > 1:
        cnn_output = Concatenate(name='cnn_concat')(conv_outputs)
    else:
        cnn_output = conv_outputs[0]
    
    # BiLSTM Layer with Attention
    bilstm_output = Bidirectional(
        LSTM(config.LSTM_UNITS, return_sequences=True, 
             dropout=0.3, recurrent_dropout=0.2,
             kernel_regularizer=tf.keras.regularizers.l2(0.001)),
        name='bilstm'
    )(cnn_output)
    
    # Attention for BiLSTM
    lstm_attention = AttentionLayer(name='lstm_attention')(bilstm_output)
    
    # BiGRU Layer with Attention
    bigru_output = Bidirectional(
        GRU(config.GRU_UNITS, return_sequences=True, 
            dropout=0.3, recurrent_dropout=0.2,
            kernel_regularizer=tf.keras.regularizers.l2(0.001)),
        name='bigru'
    )(bilstm_output)
    
    # Attention for BiGRU
    gru_attention = AttentionLayer(name='gru_attention')(bigru_output)
    
    # Concatenate attention outputs
    concatenated = Concatenate(name='attention_concat')([lstm_attention, gru_attention])
    
    # Dense Layer
    dense = Dense(config.DENSE_UNITS, activation='relu', 
                  kernel_regularizer=tf.keras.regularizers.l2(0.001),
                  name='dense')(concatenated)
    dropout = Dropout(config.DROPOUT_RATE, name='dropout')(dense)
    
    # Output Layer (Sigmoid for binary classification)
    output_layer = Dense(1, activation='sigmoid', name='output')(dropout)
    
    # Create Model
    model = Model(inputs=input_layer, outputs=output_layer, name='HinglishToxicDetector')
    
    # Compile Model with better optimizer
    model.compile(
        optimizer=Adam(learning_rate=config.LEARNING_RATE, clipnorm=1.0),
        loss='binary_crossentropy',
        metrics=['accuracy', tf.keras.metrics.Precision(), tf.keras.metrics.Recall(), 
                 tf.keras.metrics.AUC(name='auc')]
    )
    
    print("Model built successfully!")
    print("\nModel Summary:")
    model.summary()
    
    return model


def save_model(model, path):
    """Save trained model"""
    model.save(path)
    print(f"\nModel saved to {path}")


def load_model_from_file(path):
    """Load trained model"""
    model = tf.keras.models.load_model(
        path,
        custom_objects={'AttentionLayer': AttentionLayer}
    )
    print(f"Model loaded from {path}")
    return model
