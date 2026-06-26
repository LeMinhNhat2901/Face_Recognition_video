# Pipeline: Iris Recognition

Working title: **The Secret Inside Your Eye: The Mathematics of Iris Recognition**

Target duration: **600 seconds / 10:00**.

The project is intentionally split into numbered scene files. There is no full Manim assembly scene.

## Scene Files

| Shortcut | File | Manim class | Target duration |
|---|---|---|---:|
| `s00` | `scenes/s00_hook.py` | `IrisPart0Hook` | 60s |
| `s01` | `scenes/s01_why_iris.py` | `IrisPart1WhyIris` | 60s |
| `s02` | `scenes/s02_segmentation.py` | `IrisPart2Segmentation` | 105s |
| `s03` | `scenes/s03_normalization_mask.py` | `IrisPart3NormalizationMask` | 110s |
| `s04` | `scenes/s04_gabor_iriscode.py` | `IrisPart4GaborIrisCode` | 95s |
| `s05` | `scenes/s05_matching_hamming.py` | `IrisPart5MatchingHamming` | 90s |
| `s06` | `scenes/s06_probability.py` | `IrisPart6Probability` | 60s |
| `s07` | `scenes/s07_outro.py` | `IrisPart7Outro` | 20s |

Render one scene:

```powershell
python render.py s00 -ql --disable-caching --no-preview
```

Render all scene files as separate outputs:

```powershell
python render.py parts -ql --disable-caching --no-preview
```

## Voice-Over Scripts

The master script remains:

```text
tts/scripts/scripts.txt
```

Scene-level scripts:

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

Generate audio:

```powershell
powershell -ExecutionPolicy Bypass -File .\tts\generate_scene_wavs.ps1 -Scene all
```

## Beat Map

| Time | Scene | Voice-over coverage | Main visuals |
|---|---|---|---|
| 0:00-1:00 | `s00` | Secret agent door, red laser fake-out, math/probability reveal, scale numbers, core question | Eye image, scan line, Hollywood myth crossed out, translation pipeline, comparison counter |
| 1:00-2:00 | `s01` | Pupil, iris, sclera, texture, twins, left/right eye difference | Eye anatomy labels, zoom ring, texture panels |
| 2:00-3:45 | `s02` | Finding iris boundaries, naive circles fail, active contours, Fourier smoothing | Real eye overlay, red circles, contour loop, eyelids, Fourier inset |
| 3:45-5:35 | `s03` | Ring-to-strip normalization, pupil invariance, off-axis correction, mask | Annulus slicing, `I(x,y) -> I(r,theta)`, affine correction, histogram/mask |
| 5:35-7:10 | `s04` | Gabor wavelet, phase response, quantized bits, IrisCode | Gabor kernel, scanner over strip, phase plane, bit row |
| 7:10-8:40 | `s05` | XOR, masks, valid disagreements, Hamming Distance | Code/mask rows, colored XOR, MathTex formula |
| 8:40-9:40 | `s06` | Coin toss intuition, distributions, threshold, probability decision | Coins, histogram, same/different-eye curves |
| 9:40-10:00 | `s07` | Pipeline recap, identity key, iris on the move | Pipeline ribbon, ID token, corridor, final title |

## Visual Rule

The video should feel like one object being translated:

```text
eye -> iris boundary -> annulus -> strip -> wave response -> bits -> probability -> identity
```

Use concise on-screen text and keep formulas as MathTex where possible.
