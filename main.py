import tensorflow as tf
from tensorflow.keras import layers, models
import matplotlib.pyplot as plt
import os
from PIL import Image

def RunMain():
    DATA_DIR = "dataset"
    IMG_SIZE = (224, 224)
    BATCH_SIZE = 8

    print("Cleaning dataset...")
    # Loop through and delete corrupted or unreadable images
    for category in ["success", "failure"]:
        folder_path = os.path.join(DATA_DIR, category)
        if os.path.exists(folder_path):
            for filename in os.listdir(folder_path):
                filepath = os.path.join(folder_path, filename)
                try:
                    img = Image.open(filepath)
                    img.verify() # Checks if it is a valid image
                except Exception as e:
                    print(f"Deleting corrupted image: {filepath}")
                    os.remove(filepath)

    print("Analyzing")


    train_ds = tf.keras.utils.image_dataset_from_directory(
    DATA_DIR,
    validation_split=0.2,
    subset="training",
    seed=123,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE
    )

    val_ds = tf.keras.utils.image_dataset_from_directory(
    DATA_DIR,
    validation_split=0.2,
    subset="validation",
    seed=123,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE
    )

    AUTOTUNE = tf.data.AUTOTUNE
    train_ds = train_ds.cache().prefetch(buffer_size=AUTOTUNE)
    val_ds = val_ds.cache().prefetch(buffer_size=AUTOTUNE)

    base_model = tf.keras.applications.MobileNetV2(
    input_shape=IMG_SIZE + (3,),
    include_top=False, 
    weights='imagenet'
    )

    base_model.trainable = False

    model = models.Sequential([
    layers.Rescaling(1./127.5, offset=-1, input_shape=IMG_SIZE + (3,)), # Normalize pixel values
    base_model,
    layers.GlobalAveragePooling2D(),
    layers.Dropout(0.2), # Prevents overfitting
    layers.Dense(1) # Output: 1 number (Positive vs Negative)
    ])

    base_learning_rate = 0.0002
    model.compile(optimizer=tf.keras.optimizers.Adam(learning_rate=base_learning_rate),
    loss=tf.keras.losses.BinaryCrossentropy(from_logits=True),
    metrics=['accuracy'])

    # 5. Train
    print("Starting training...")
    history = model.fit(
    train_ds,
    epochs=20,
    validation_data=val_ds
    )

    # 6. Save the Model
    model.save('model.keras')