<div align="center">

# Satellite Temporal Interpolation using Optical Flow & AI

### Enhancing Temporal Resolution of Satellite Imagery through Artificial Intelligence

<p align="center">

<img src="https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white"/>

<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white"/>

<img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white"/>

<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>

<img src="https://img.shields.io/badge/ISRO-Hackathon%202026-orange?style=for-the-badge"/>

</p>

![GitHub stars](https://img.shields.io/github/stars/sakshi-exe/satellite-temporal-interpolation?style=social)
![GitHub forks](https://img.shields.io/github/forks/sakshi-exe/satellite-temporal-interpolation?style=social)
![GitHub last commit](https://img.shields.io/github/last-commit/sakshi-exe/satellite-temporal-interpolation)
![GitHub repo size](https://img.shields.io/github/repo-size/sakshi-exe/satellite-temporal-interpolation)

### Synthesizing the Satellite Frames That Never Existed

Built for **ISRO Hackathon 2026**

</div>

---

# Overview

Satellite imagery often suffers from low temporal resolution due to revisit intervals, cloud cover, and acquisition limitations. This project reconstructs intermediate satellite images using **RAFT Optical Flow** and **Image Warping** to generate missing observations between two available timestamps.

Given two satellite images:

- Day 1
- Day 5

the system generates:

- Day 2
- Day 3
- Day 4

providing a smoother and more continuous temporal sequence for Earth observation applications.

---

# Features

- AI-powered Satellite Temporal Interpolation
- RAFT Optical Flow Integration
- Dense Motion Estimation
- Intermediate Frame Generation
- Optical Flow Visualization
- Image Warping Pipeline
- Interactive Streamlit Dashboard
- Performance Evaluation
- Download Generated Frames
- Download Reports

---

# Workflow

```text
          Day 1 Image                Day 5 Image
                │                        │
                └──────────┬─────────────┘
                           │
                  Image Preprocessing
                           │
                           ▼
                RAFT Optical Flow Model
                           │
                           ▼
                  Motion Estimation
                           │
                           ▼
                    Image Warping
                           │
                           ▼
          Day 2 • Day 3 • Day 4 Generation
                           │
                           ▼
              SSIM • PSNR • RMSE Evaluation
                           │
                           ▼
               Streamlit Dashboard
```

---

# Technology Stack

| Category | Technology |
|-----------|------------|
| Programming Language | Python |
| AI Framework | PyTorch |
| Model | RAFT Optical Flow |
| Image Processing | OpenCV, NumPy |
| Visualization | Matplotlib |
| Evaluation | Scikit-image |
| Dashboard | Streamlit |
| Version Control | Git & GitHub |

---

# Project Structure

```text
satellite-temporal-interpolation/

├── app/
│   ├── assets/
│   ├── animations.py
│   ├── components.py
│   ├── helpers.py
│   ├── main.py
│   ├── pipeline.py
│   └── styles.py
│
├── data/
│   ├── raw/
│   └── outputs/
│
├── preprocessing/
├── interpolation/
├── evaluation/
├── visualization/
├── models/
│   ├── RAFT/
│   └── weights/
│
├── requirements.txt
├── run.py
└── README.md
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/sakshi-exe/satellite-temporal-interpolation.git
```

Navigate to the project

```bash
cd satellite-temporal-interpolation
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

### Windows

```bash
venv\Scripts\activate
```

### macOS / Linux

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Project

```bash
streamlit run run.py
```

---

# Evaluation Metrics

| Metric | Score |
|---------|-------|
| SSIM | 0.0521 |
| PSNR | 9.91 dB |
| RMSE | 81.52 |

---

# Applications

- Earth Observation
- Remote Sensing
- Disaster Monitoring
- Climate Analysis
- Agriculture
- Urban Planning
- Environmental Monitoring
- Change Detection

---

# Future Scope

- Multi-Spectral Satellite Support
- Cloud Removal
- GAN-based Image Refinement
- Real-Time Processing
- Integration with ISRO Satellite Datasets
- Cloud Deployment

---

# Contributing

Contributions are welcome.

If you have ideas for improvements, bug fixes, or new features:

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push your branch.
5. Open a Pull Request.

For major changes, please create an Issue first to discuss your proposal.

---

# Maintainer

## Developed and Maintained by **Sakshi Rakhade**

Artificial Intelligence & Machine Learning Enthusiast with a passion for Computer Vision, Remote Sensing, and Open Source Development.

I enjoy building intelligent systems that solve real-world problems through AI and continuously explore emerging technologies in Machine Learning and Geospatial Intelligence.

---

# Open for Collaboration

I am always open to collaborating on projects involving:

- Artificial Intelligence
- Machine Learning
- Computer Vision
- Remote Sensing
- Satellite Image Processing
- Deep Learning
- Geospatial AI
- Open Source Projects

If you're working on something exciting, feel free to connect.

---

# Connect

**GitHub**

https://github.com/sakshi-exe

**LinkedIn**

https://www.linkedin.com/in/sakshi-rakhade-9081a332a/

**Email**

sakshirakhade9@gmail.com

---

# License

This project is licensed under the MIT License.

---

<div align="center">


### If you found this project useful, consider giving it a ⭐

**Developed and Maintained by Sakshi Rakhade**

Open to Research • Collaboration • Open Source Contributions

</div>
