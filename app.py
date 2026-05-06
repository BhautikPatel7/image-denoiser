import streamlit as st
import cv2
import numpy as np
from PIL import Image
from io import BytesIO


st.set_page_config(page_title="Image Denoising Tool", layout="centered")
st.title("🧹 Image Denoising Tool")

st.write("Upload a noisy image and apply blur filters")

uploaded_file = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)

    img = np.array(image)
    st.subheader("Original Image")
    st.image(img, use_column_width=True)

    blur_type = st.selectbox(
        "Choose Blur Type",
        ["Gaussian Blur", "Median Blur"]
    )

    k = st.slider("Blur Strength (Kernel Size)", 1, 25, 5, step=2)
    if k % 2 == 0:
        k += 1

    if blur_type == "Gaussian Blur":
        result = cv2.GaussianBlur(img, (k, k), 0)
    else:
        result = cv2.medianBlur(img, k)

    st.subheader("Processed Image")
    st.image(result, use_column_width=True)

    result_img = Image.fromarray(result)
    buf = BytesIO()
    result_img.save(buf, format="PNG")
    st.download_button(
        "Download Processed Image",
        data=buf.getvalue(),
        file_name="denoised.png",
        mime="image/png"
    )