# Satellite Temporal Interpolation using Optical Flow and AI

> ISRO Hackathon Project – AI-based Temporal Resolution Enhancement for Satellite Imagery

## 📌 Overview

Satellite imagery is often affected by low temporal resolution due to cloud cover, revisit intervals, and missing observations. This project generates intermediate satellite images between two available timestamps using Optical Flow and AI-based image warping.

Given:

- Day 1 Satellite Image
- Day 5 Satellite Image

The system generates:

-  Day 2
-  Day 3
-  Day 4

using RAFT Optical Flow and image warping techniques.

---

##  Features

- Optical Flow Estimation using RAFT
- AI-based Temporal Image Interpolation
- Intermediate Satellite Image Generation
- Image Warping
- Flow Visualization
- Evaluation using:
  - SSIM
  - PSNR
  - RMSE
- Interactive Streamlit Dashboard
- Modular Project Structure
- ISRO-inspired Professional UI

---

##  Project Architecture

```
Day 1 Image
      │
      ▼
Preprocessing
      │
      ▼
RAFT Optical Flow
      │
      ▼
Motion Flow Map
      │
      ▼
Image Warping
      │
      ▼
Generate Day2 Day3 Day4
      │
      ▼
Evaluation Metrics
      │
      ▼
Interactive Streamlit Dashboard
```

---

##  Project Structure

```
satellite-temporal-interpolation/
│
├── app/
│   ├── app.py
│   ├── pipeline.py
│   ├── components.py
│   ├── styles.py
│   ├── animations.py
│   ├── helpers.py
│   └── __init__.py
│
├── preprocessing/
├── interpolation/
├── models/
│   ├── RAFT/
│   └── weights/
│
├── data/
│   ├── raw/
│   └── outputs/
│
├── evaluation/
├── visualization/
├── notebooks/
├── README.md
└── package.json
```

---

##  Technologies Used

- Python
- PyTorch
- RAFT Optical Flow
- OpenCV
- NumPy
- Streamlit
- Matplotlib
- Scikit-Image

---

##  Evaluation Metrics

The generated images are evaluated using:

- Structural Similarity Index (SSIM)
- Peak Signal-to-Noise Ratio (PSNR)
- Root Mean Square Error (RMSE)

Example:

| Metric | Value |
|---------|--------|
| SSIM | 0.0521 |
| PSNR | 9.91 dB |
| RMSE | 81.52 |

---

## ▶ Installation

Clone the repository

```bash
git clone https://github.com/sakshi-exe/satellite-temporal-interpolation.git
```

Move into the project

```bash
cd satellite-temporal-interpolation
```

Create virtual environment

```bash
python -m venv venv
```

Activate environment

### macOS/Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app/app.py
```

The application will open at

```
http://localhost:8501
```

---

##  Input

- Day1 Satellite Image
- Day5 Satellite Image

---

##  Output

- Day2 Image
- Day3 Image
- Day4 Image
- Optical Flow Visualization
- Evaluation Metrics

---

##  Future Improvements

- Transformer-based interpolation
- Multi-temporal interpolation
- Cloud removal
- Sentinel-2 time-series support
- Real-time satellite visualization
- GPU optimization

---

