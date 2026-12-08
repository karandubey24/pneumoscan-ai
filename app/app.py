import json
from pathlib import Path

import cv2
import numpy as np
import streamlit as st
import tensorflow as tf
from PIL import Image
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

import ui

IMG = 224
ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "models" / "pneumoscan_mobilenetv2.keras"
THR_PATH = ROOT / "models" / "threshold.json"

st.set_page_config(page_title="PneumoScan AI", page_icon="🫁", layout="wide")
st.markdown(ui.CSS, unsafe_allow_html=True)
st.sidebar.markdown(ui.sidebar_html(), unsafe_allow_html=True)


@st.cache_resource(show_spinner="Waking up the AI...")
def load_all():
    model = tf.keras.models.load_model(str(MODEL_PATH), compile=False)
    with open(THR_PATH) as f:
        thr = float(json.load(f)["threshold"])
    grad = tf.keras.Model(model.inputs, [model.get_layer("out_relu").output, model.output])
    return model, grad, thr


def gradcam(grad_model, img_rgb):
    x = cv2.resize(img_rgb, (IMG, IMG)).astype("float32")
    x = preprocess_input(np.expand_dims(x, 0))
    with tf.GradientTape() as tape:
        conv, p = grad_model(x)
        score = p[:, 0]
    grads = tape.gradient(score, conv)
    weights = tf.reduce_mean(grads, axis=(0, 1, 2))
    cam = tf.reduce_sum(conv[0] * weights, axis=-1).numpy()
    cam = np.maximum(cam, 0)
    cam = cam / (cam.max() + 1e-8)
    return cam, float(p[0, 0])


def overlay(img_rgb, cam, alpha=0.4):
    cam = cv2.resize(cam, (img_rgb.shape[1], img_rgb.shape[0]))
    heat = cv2.applyColorMap(np.uint8(255 * cam), cv2.COLORMAP_JET)
    heat = cv2.cvtColor(heat, cv2.COLOR_BGR2RGB)
    return cv2.addWeighted(img_rgb, 1 - alpha, heat, alpha, 0)


def fit(img, size=450):
    h, w = img.shape[:2]
    s = size / max(h, w)
    return cv2.resize(img, (int(w * s), int(h * s)))


if not MODEL_PATH.exists() or not THR_PATH.exists():
    st.error("Model files not found. Put pneumoscan_mobilenetv2.keras and threshold.json in the models folder.")
    st.stop()

model, grad_model, thr = load_all()

st.markdown(ui.hero(), unsafe_allow_html=True)
tab_check, tab_how, tab_limits = st.tabs(["🔍 Check an X-ray", "📘 How it works", "⚠️ Limits"])

with tab_check:
    st.markdown(ui.steps(), unsafe_allow_html=True)
    file = st.file_uploader("Drop a chest X-ray here", type=["jpg", "jpeg", "png"])
    if file is None:
        st.markdown(ui.empty_state(), unsafe_allow_html=True)
    else:
        try:
            img = np.array(Image.open(file).convert("RGB"))
        except Exception:
            st.error("Sorry, this file could not be read as an image. Please try a JPG or PNG.")
            st.stop()
        with st.spinner("The AI is looking at your X-ray..."):
            cam, prob = gradcam(grad_model, img)
        st.markdown(ui.verdict(prob, thr) + ui.meter(prob, thr), unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        c1.markdown(ui.caption("Your X-ray"), unsafe_allow_html=True)
        c1.image(fit(img))
        c2.markdown(ui.caption("Where the AI looked"), unsafe_allow_html=True)
        c2.image(fit(overlay(img, cam)))
        st.markdown(ui.heat_legend(), unsafe_allow_html=True)

with tab_how:
    st.markdown(ui.info_cards(), unsafe_allow_html=True)
    st.markdown(ui.results_card(), unsafe_allow_html=True)

with tab_limits:
    st.markdown(ui.limits_card(), unsafe_allow_html=True)

st.markdown(ui.footer(), unsafe_allow_html=True)
