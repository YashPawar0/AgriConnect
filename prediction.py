import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from sklearn.preprocessing import LabelEncoder
import pandas as pd

# Load model
model = load_model("produce_model.h5")

# Recreate label encoder
data = pd.read_csv("sensor_data.csv")
label_encoder = LabelEncoder()
label_encoder.fit(data['grade'])

# Example input (replace with Arduino data later)
weight = 150
volume = 200
density = weight / volume

sample = np.array([[weight, volume, density]])

pred = model.predict(sample)
grade = label_encoder.inverse_transform([np.argmax(pred)])[0]

print("Predicted Grade:", grade)

