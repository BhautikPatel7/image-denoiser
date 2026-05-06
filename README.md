# Image Denoising Tool — Free Online Image Noise Remover

A lightweight, browser-based **image denoising tool** built with Python, Streamlit, and OpenCV. Upload a noisy or grainy photo, apply a Gaussian or Median blur filter, and download the cleaned-up image — no installation, no signup, no GPU required.

**Live app:** [https://image-denoiser.streamlit.app/](https://image-denoiser.streamlit.app/)

---

## What It Does

This tool helps you remove common types of image noise using **classical computer vision filters**:

- **Gaussian Blur** — smooths random, grainy noise (great for low-light photos).
- **Median Blur** — removes salt-and-pepper noise (perfect for scanned or old images) while preserving edges better.

You control the **kernel size** with a slider to balance noise removal against image sharpness.

## Features

- Upload `.jpg`, `.jpeg`, or `.png` images
- Choose between Gaussian and Median blur
- Adjust blur strength interactively
- Preview the original and processed images side-by-side
- Download the denoised image with one click
- 100% in-browser — your images are processed and never stored

## Use Cases

- Cleaning up grainy smartphone photos taken in low light
- Restoring scanned old or printed photographs
- Removing speckle noise from screenshots or compressed images
- Learning classical image-processing techniques visually

## Tech Stack

- **Streamlit** — interactive Python web framework
- **OpenCV (headless)** — image filtering
- **NumPy** & **Pillow** — image array handling

## Run Locally

```bash
git clone <your-repo-url>
cd image-denoiser
pip install -r requirements.txt
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

## Requirements

```
streamlit
opencv-python-headless
numpy
pillow
```

## Roadmap

- Add **Bilateral filter** for edge-preserving denoising
- Show **PSNR / SSIM** quality metrics
- Side-by-side comparison slider
- Optional deep-learning denoiser (DnCNN / Restormer)

## Keywords

image denoiser, online image noise remover, remove noise from photo, gaussian blur tool, median blur tool, opencv streamlit app, python image processing, free photo denoise web app

## License

MIT — free to use, modify, and share.
