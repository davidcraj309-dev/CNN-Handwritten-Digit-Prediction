import streamlit as st
import numpy as np
import tensorflow as tf
from PIL import Image, ImageOps

# 1. Application title
st.title("CNN Handwritten Digit Recognition")

# 2. Load trained model
model = tf.keras.models.load_model("mnist_cnn.keras")

# 3. Upload image
file = st.file_uploader("Upload a digit image", type=["png", "jpg", "jpeg"])

if file is not None:

    # 4. Convert image to grayscale
    image = Image.open(file).convert("L")

    st.image(image, width=200)

    # 5. Convert white background to black
    if np.array(image).mean() > 127:
        image = ImageOps.invert(image)

    # 6. Resize image
    image = image.resize((28, 28))

    # 7. Normalize image
    image = np.array(image) / 255.0

    # 8. Reshape image for CNN
    image = image.reshape(1, 28, 28, 1)

    # 9. Predict digit
    prediction = model.predict(image)

    digit = np.argmax(prediction)

    confidence = np.max(prediction) * 100

    # 10. Display result
    st.success(f"Predicted Digit: {digit}")

    st.write(f"Confidence: {confidence:.2f}%")