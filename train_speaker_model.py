import tensorflow as tf
import numpy as np
from sklearn.model_selection import KFold
from sklearn.preprocessing import LabelEncoder
from scipy.io import wavfile
import os

# Load datasets
class DatasetLoader:
    def __init__(self, data_dirs):
        self.data_dirs = data_dirs

    def load_data(self):
        # Load data from provided directories
        # ... Implementation ...
        pass

# Process audio files to extract features
def extract_features(signal):
    mfccs = ... # Perform MFCC on signal with reduced features
    delta = ... # Calculate delta
    delta_delta = ... # Calculate delta-delta
    return np.concatenate((mfccs, delta, delta_delta), axis=0)

# Define lightweight model architecture
def build_model(input_shape):
    model = tf.keras.Sequential([
        tf.keras.layers.Input(shape=input_shape),
        tf.keras.layers.Dense(64, activation='relu'),
        tf.keras.layers.Dropout(0.5),
        tf.keras.layers.Dense(3, activation='softmax')
    ])
    return model

# Train model with data augmentation and evaluation
def train_model(data):
    # Data augmentation steps
    # ... Implementation ...
    kf = KFold(n_splits=5)
    for train_index, test_index in kf.split(data):
        # Split data into train and test
        pass

# Serialize the model for STM32
def serialize_model(model, filepath):
    # Save the model in TensorFlow Lite format
    tf_model = tfmot.sparsity.keras.prune_low_magnitude(model)
    filepath = f'./model.tflite'
    tf.saved_model.save(tf_model, filepath)

# Main function
if __name__ == '__main__':
    data_loader = DatasetLoader(['path_to_omar_data', 'path_to_osama_data', 'path_to_helmy_data'])
    data = data_loader.load_data()
    features = extract_features(data)
    model = build_model(features.shape[1:])
    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
    train_model(features)
    serialize_model(model, 'model.tflite')
