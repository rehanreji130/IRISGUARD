import numpy as np
import tensorflow as tf
from sklearn.metrics import classification_report
from tensorflow.keras.preprocessing.image import ImageDataGenerator

MODEL_PATH = r"D:\drunk detection\model\model.keras"
DATA_DIR = r"D:\drunk detection\testdata"
IMG_SIZE = (256, 256)
BATCH_SIZE = 16

model = tf.keras.models.load_model(MODEL_PATH)

# ❌ NO validation_split for test data
datagen = ImageDataGenerator(rescale=1./255)

test_data = datagen.flow_from_directory(
    DATA_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    shuffle=False
)

y_pred_prob = model.predict(test_data)
y_pred = np.argmax(y_pred_prob, axis=1)
y_true = test_data.classes

print(classification_report(y_true, y_pred))
