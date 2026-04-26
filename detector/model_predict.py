import cv2
import numpy as np
import tensorflow as tf
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "model" / "model.keras"

model = tf.keras.models.load_model(
    MODEL_PATH,
    compile=False,
    safe_mode=False
)

def preprocess_image(image):
    image = cv2.resize(image, (256, 256))
    image = image / 255.0
    image = np.expand_dims(image, axis=0)
    return image

def predict_drunk(image):
    img = preprocess_image(image)
    pred = model.predict(img, verbose=0)
    cls = np.argmax(pred)

    CLASS_NAMES = {0: "DRUNK", 1: "SOBER"}
    return CLASS_NAMES[cls]

