import pandas as pd
import numpy as np
import tensorflow as tf
from tensorflow.keras.utils import to_categorical
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

# Load dataset
data = pd.read_csv("sensor_data.csv")

# Features
X = data[['weight', 'volume', 'density']].values

# Labels
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(data['grade'])
y = to_categorical(y_encoded, num_classes=4)

# Split
X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2)

# Model
def build_model():
    inp = tf.keras.Input(shape=(3,))
    x = tf.keras.layers.Dense(64, activation='relu')(inp)
    x = tf.keras.layers.Dense(32, activation='relu')(x)
    x = tf.keras.layers.Dense(16, activation='relu')(x)
    out = tf.keras.layers.Dense(4, activation='softmax')(x)

    model = tf.keras.Model(inp, out)
    model.compile(optimizer='adam',
                  loss='categorical_crossentropy',
                  metrics=['accuracy'])
    return model

model = build_model()

# Train
model.fit(X_train, y_train,
          validation_data=(X_val, y_val),
          epochs=20,
          batch_size=32)

# Save model
model.save("produce_model.h5")

print("✅ Model trained and saved")

