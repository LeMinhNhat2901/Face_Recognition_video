# External Assets

Use external assets sparingly: they should make the iris-recognition problem feel real, while Manim still explains the algorithm.

Recommended ratio:

```text
30% real/cinematic assets
70% Manim algorithm visuals
```

## Minimal Set To Download

Put downloaded files in this folder using the exact filenames below.

For the detailed image-only checklist with filenames, locations, search keywords, and visual purpose, use:

```text
assets/external/needed_images.md
```

| Priority | Filename | Type | Used for | Notes |
|---|---|---|---|---|
| Required | `eye_closeup_main.png` | image | anatomy, segmentation, raw eye image | Clear eye close-up. Iris and pupil should be visible. Prefer high resolution. |
| Required | `iris_person_A_1.png` | image | matching demo | Cropped iris or close-up eye for Code A. |
| Required | `iris_person_B_1.png` | image | matching demo | Different person's iris for Code B. |
| Strongly recommended | `eye_with_eyelashes.png` | image | eyelash mask demo | Eye image where eyelashes cover part of the iris. |
| Optional | `iris_person_A_2.png` | image | same-eye comparison | Same eye as A, different capture angle/light, if available. |
| Optional | `airport_gate_or_scanner.png` | image | hook/outro | Avoid copyrighted movie stills. Use licensed/stock/security-gate style imagery. |
| Optional | `scanner_short_clip.mp4` | video | hook only | 3-5 seconds max. Only use if licensing is clear. |
| Optional | `scan_beep.wav` | audio | hook scan | Short, subtle. |
| Optional | `error_buzz.wav` | audio | Hollywood failure beat | Short, comedic, not loud. |
| Optional | `whoosh.wav` | audio | annulus to strip | Soft transition. |
| Optional | `bit_click.wav` | audio | XOR/bit reveal | Very quiet percussive click. |
| Optional | `soft_pop.wav` | audio | threshold/decision | Short UI-style pop. |
| Optional | `background_ambient.mp3` | audio | whole video bed | Low-volume, minimal, no strong melody. |

If you want the fastest useful upgrade, download only:

```text
eye_closeup_main.png
iris_person_A_1.png
iris_person_B_1.png
eye_with_eyelashes.png
scan_beep.wav
error_buzz.wav
```

## Credits

Every downloaded asset must be recorded in:

```text
assets/external/credits.csv
```

Keep the source URL, author, license, and access date.
