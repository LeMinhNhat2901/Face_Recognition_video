# TTS

Scene-level voice-over scripts and generated audio outputs.

Master script:

```text
tts/scripts/scripts.txt
```

Scene scripts:

```text
tts/scripts/s00_hook.txt
tts/scripts/s01_why_iris.txt
tts/scripts/s02_segmentation.txt
tts/scripts/s03_normalization_mask.txt
tts/scripts/s04_gabor_iriscode.txt
tts/scripts/s05_matching_hamming.txt
tts/scripts/s06_probability.txt
tts/scripts/s07_outro.txt
```

Generated WAV files go under:

```text
tts/outputs/
```

## Chatterbox Setup

Use a separate conda environment so Chatterbox does not disturb the Manim render environment:

```powershell
conda create -n chatterbox python=3.11 -y
conda activate chatterbox
python -m pip install --upgrade pip setuptools wheel
pip install chatterbox-tts
pip install --force-reinstall torch==2.6.0+cu124 torchaudio==2.6.0+cu124 torchvision==0.21.0+cu124 --index-url https://download.pytorch.org/whl/cu124
```

Generate one scene voice-over:

```powershell
powershell -ExecutionPolicy Bypass -File .\tts\generate_scene_wavs.ps1 -Scene s00
```

Generate all scene voice-overs:

```powershell
powershell -ExecutionPolicy Bypass -File .\tts\generate_scene_wavs.ps1 -Scene all
```
