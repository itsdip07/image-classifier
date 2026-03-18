import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

# Page config
st.set_page_config(page_title="Universal AI Classifier", layout="centered")

st.title(" Universal Image Classifier ")
st.write("Upload any image and AI will predict what it is")

# Load model (cached)
@st.cache_resource
def load_model():
    return tf.keras.applications.MobileNetV2(weights="imagenet")

model = load_model()

# Upload image
uploaded_file = st.file_uploader("Upload Image", type=["jpg", "png", "jpeg"])

if uploaded_file:
    img = Image.open(uploaded_file).convert("RGB")
    st.image(img, caption="Uploaded Image", use_column_width=True)

    with st.spinner(" Analyzing image..."):
        # Preprocess
        img_resized = img.resize((224, 224))
        img_array = np.array(img_resized)
        img_array = tf.keras.applications.mobilenet_v2.preprocess_input(img_array)
        img_array = np.expand_dims(img_array, axis=0)

        # Prediction
        predictions = model.predict(img_array)
        decoded = tf.keras.applications.mobilenet_v2.decode_predictions(predictions, top=5)[0]

    #  Best prediction
    best = decoded[0]
    best_name = best[1].replace("_", " ")
    best_conf = best[2] * 100

    st.success(f" Best Match: {best_name} ({best_conf:.2f}%)")

    #  Show predictions with progress bars
    st.subheader(" Top Predictions:")
    labels = []
    confidences = []

    for label in decoded:
        name = label[1].replace("_", " ")
        confidence = label[2] * 100

        labels.append(name)
        confidences.append(confidence)

        st.markdown(f"**{name}**")
        st.progress(int(confidence))
        st.write(f"{confidence:.2f}%")

    #  Graph
    st.subheader(" Prediction Graph")

    fig, ax = plt.subplots()
    ax.barh(labels, confidences)
    ax.set_xlabel("Confidence (%)")
    ax.set_title("Top Predictions")

    st.pyplot(fig)