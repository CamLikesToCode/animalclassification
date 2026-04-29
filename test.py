import tensorflow as tf
import numpy as np


def RunTest(success_search, failure_search, image):
    MODEL = tf.keras.models.load_model("model.keras")
    IMAGE = image

    img = tf.keras.utils.load_img(IMAGE, target_size = (224, 224))
    img_array = tf.keras.utils.img_to_array(img)
    img_array = tf.expand_dims(img_array, 0)

    predictions = MODEL.predict(img_array)
    score = tf.nn.sigmoid(predictions[0][0])
    print(predictions)
    score_float = float(score)

    results = f"This image is {round(score_float*100, 2)}% to be a(n) {success_search} and {round((1-score_float)*100, 2)}% to be a(n) {failure_search}"
    return results
