# 👁️ Iris Recognition Video Pipeline 🎬

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/downloads/)
[![Manim](https://img.shields.io/badge/Manim-0.18.0-blue.svg)](https://www.manim.community/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.6.0-orange.svg)](https://pytorch.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

> "The eyes are the windows to the soul, and in the digital age, they are the keys to identity." 

This project is a comprehensive **Manim** animation pipeline for generating a high-quality educational video on **Iris Recognition**. It breaks down complex biometric concepts into visually engaging and easily understandable scenes, complete with synchronized AI-generated voice-overs.

---

## 📚 Table of Contents

1. [Project Overview 👥](#1-project-overview-)
2. [Video Chapters & Structure 📊](#2-video-chapters--structure-)
3. [Key Features 💡](#3-key-features-)
4. [File Structure 📂](#4-file-structure-)
5. [How to Run the Project 🚀](#5-how-to-run-the-project-)
6. [Text-to-Speech (TTS) Setup 🗣️](#6-text-to-speech-tts-setup-️)
7. [Technologies & Dependencies 📦](#7-technologies--dependencies-)
8. [Contact & Contribution 📧](#8-contact--contribution-)
9. [Academic Information 🎓](#9-academic-information-)

---

## 1. Project Overview 👥

This repository houses the source code to render an educational video explaining the complete pipeline of Iris Recognition technology. The video is built using **Manim** (the mathematical animation engine) and organized sequentially from an introductory hook to the final outro.

The animation sequences are fully automated and synchronized with Text-to-Speech (TTS) audio generated via **Chatterbox**.

---

## 2. Video Chapters & Structure 📊

The video is divided into 8 distinct numbered scenes (`s00` to `s07`), each focusing on a specific step of the iris recognition pipeline:

*   **`s00` Hook:** An engaging introduction to biometrics.
*   **`s01` Why Iris:** Explaining the unique advantages of using the iris for identification.
*   **`s02` Segmentation:** Locating the inner (pupil) and outer (sclera) boundaries of the iris.
*   **`s03` Normalization & Mask:** Unrolling the circular iris into a rectangular block (Daugman's Rubber Sheet Model) and masking out eyelids/eyelashes.
*   **`s04` Gabor & IrisCode:** Applying 2D Gabor filters to extract phase information and generate a binary IrisCode template.
*   **`s05` Matching & Hamming:** Comparing two IrisCodes using the Fractional Hamming Distance.
*   **`s06` Probability:** The statistical foundation of why iris recognition is incredibly accurate.
*   **`s07` Outro:** Summary and concluding thoughts.

---

## 3. Key Features 💡

*   **Modular Scene Design:** Each chapter is a standalone Python script, allowing for fast, isolated rendering and testing.
*   **Automated Voice-Overs:** Integration with a powerful local TTS engine (Chatterbox) to generate high-quality narration from text scripts.
*   **Educational Visualizations:** Complex mathematical concepts (like Gabor filters and Hamming distance) are broken down using Manim's elegant 2D/3D visual language.
*   **Batch Processing:** Included PowerShell scripts to generate all scene audios or render all video parts automatically.

---

## 4. File Structure 📂

```text
Face_Recognition_video/
├── requirements.txt            # Manim & project Python dependencies
├── render.py                   # Master rendering script
├── README.md                   # This file
├── .gitignore                  # Git ignore rules
│
├── assets/                     # 🖼️ Images, icons, sounds, and textures
├── docs/                       # 📝 Documentation files
├── media/                      # 🎥 Generated Manim media (ignored by git)
│
├── scenes/                     # 🎬 Manim animation scripts
│   ├── common/                 # Shared base scenes and logic
│   │   ├── base_scene.py
│   │   └── iris_base.py
│   ├── s00_hook.py
│   ├── s01_why_iris.py
│   ├── s02_segmentation.py
│   ├── s03_normalization_mask.py
│   ├── s04_gabor_iriscode.py
│   ├── s05_matching_hamming.py
│   ├── s06_probability.py
│   └── s07_outro.py
│
├── scripts/                    # Extra python scripts
│   └── generate_chatterbox_tts.py
│
├── tts/                        # 🗣️ Voice-over and scripts
│   ├── generate_scene_wavs.ps1 # PowerShell script to generate TTS
│   ├── README.md               # TTS documentation
│   ├── scripts/                # Text scripts for each scene
│   │   ├── scripts.txt         # Master narration script
│   │   ├── s00_hook.txt
│   │   └── ... (s01 to s07 txt files)
│   └── outputs/                # Generated WAV files
│       ├── s00_hook.wav
│       └── ... (s01 to s07 wav files)
│
├── utils/                      # 🛠️ Helper modules
│   └── animation_helpers.py    # Reusable animation functions
│
└── config.py                   # Global configuration variables
```

---

## 5. How to Run the Project 🚀

### Prerequisites
*   Python 3.11 or higher
*   `conda` (Recommended for environment management)
*   [FFmpeg](https://ffmpeg.org/) (Required by Manim for video rendering)
*   [LaTeX](https://www.miktex.org/) (Optional, but recommended for rendering mathematical formulas in Manim)

⚠️ **Important Note on Environments:** It is highly recommended to use **two separate conda environments** for this project. One environment (`manim_env`) dedicated to video rendering, and another (`chatterbox`) dedicated to generating Text-to-Speech audio. This prevents dependency conflicts between Manim and PyTorch/Chatterbox.

### 5.1: Clone the Repository
```bash
git clone https://github.com/LeMinhNhat2901/Face_Recognition_video.git
cd Face_Recognition_video
```

### 5.2: Create and Activate Manim Environment (Video Rendering)
Using `conda` (Recommended):
```bash
# Create the environment for Manim
conda create -n manim_env python=3.11 -y

# Activate the environment
conda activate manim_env
```

### 5.3: Install Manim Dependencies
```bash
pip install -r requirements.txt
```

### 5.4: Rendering Scenes
With the `manim_env` activated, you can use the provided `render.py` script to generate the video scenes.

**Render a specific scene (e.g., s00, s03):**
```powershell
python render.py s00 -ql --disable-caching --no-preview
python render.py s03 -ql --disable-caching --no-preview
```

**Available rendering shortcuts:**
*   `s00` to `s07`: Render individual scenes.
*   `parts`: Render all 8 section scenes as separate outputs.

**Render all parts at once:**
```powershell
python render.py parts -ql --disable-caching --no-preview
```

---

## 6. Text-to-Speech (TTS) Setup 🗣️

Voice-overs are generated using **Chatterbox**. As mentioned earlier, use a **separate** conda environment so Chatterbox does not disturb the Manim rendering environment.

### 6.1: Create Chatterbox Environment
```bash
# Deactivate the current environment if you are in one
conda deactivate

# Create and activate a separate environment for TTS
conda create -n chatterbox python=3.11 -y
conda activate chatterbox
```

### 6.2: Install TTS Dependencies
```bash
# Install TTS dependencies
python -m pip install --upgrade pip setuptools wheel
pip install chatterbox-tts
# Install PyTorch with CUDA support (adjust cu124 based on your CUDA version if needed)
pip install --force-reinstall torch==2.6.0+cu124 torchaudio==2.6.0+cu124 torchvision==0.21.0+cu124 --index-url https://download.pytorch.org/whl/cu124
```

### 6.3: Generating Audio Files

Once the `chatterbox` environment is set up and activated, you can generate the audio files using the provided PowerShell script.

**Generate audio for a single scene (e.g., s00):**
```powershell
powershell -ExecutionPolicy Bypass -File .\tts\generate_scene_wavs.ps1 -Scene s00
```

**Generate audio for ALL scenes:**
```powershell
powershell -ExecutionPolicy Bypass -File .\tts\generate_scene_wavs.ps1 -Scene all
```

---

## 7. Technologies & Dependencies 📦

*   **Animation Engine:** `Manim Community`
*   **Video rendering:** `FFmpeg`
*   **Mathematics & Matrices:** `LaTeX`
*   **Text-to-Speech (TTS):** `Chatterbox TTS`
*   **Deep Learning (for TTS):** `PyTorch`, `torchaudio`, `torchvision`
*   **Scripting:** `Python`, `PowerShell`

A complete list of Python dependencies is available in `requirements.txt`.

---

## 8. Contact & Contribution 📧

Questions, feedback, and contributions are welcome! Please feel free to open an issue or contact the project lead.

*   **Project Lead:** Lê Minh Nhật - [GitHub Profile](https://github.com/LeMinhNhat2901)
*   **Email:** nhat29012005@gmail.com

---

## 9. Academic Information 🎓

### Course Details

*   **Course Name:** Recognition
*   **Department:** Faculty of Information Technology, University of Science (VNU-HCM)
*   **Academic Year:** 2025-2026

### Instructors

*   **Nguyễn Thanh Tình** - <nttinh@fit.hcmus.edu.vn>

### Academic Integrity Commitment

This project adheres to the highest standards of academic integrity:

*   All source code is original work or properly cited.
*   References, libraries, and external resources are clearly acknowledged.
*   Collaboration is limited to permitted group discussions and teamwork as allowed by the course.
*   No plagiarism or unauthorized code sharing has occurred.

---

**© 2026 University of Science (VNU-HCMC)**  

---

**⭐ If you find this project helpful for learning about biometrics or Manim, please consider giving it a star!**
