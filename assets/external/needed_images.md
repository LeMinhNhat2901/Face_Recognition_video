# Needed External Images

Use this file as the download checklist for the iris-recognition video. Put each downloaded image in `assets/external/` with the exact filename listed below. After downloading, record the source in `assets/external/credits.csv`.

The video should still feel like a Manim explanation, not a slideshow. These images are only anchors for realism; the algorithmic steps should be explained by overlays, transforms, masks, bit rows, and probability plots.

## Quick Priority

Download these first:

1. `eye_closeup_main.png`
2. `eye_with_eyelashes.png`
3. `iris_person_A_1.png`
4. `iris_person_B_1.png`

Optional, but useful if you find good licensed images:

5. `iris_person_A_2.png`
6. `airport_gate_or_scanner.png`

## Image Checklist

| Priority | Filename | Put Here | Used In | Search Keywords | What To Look For | Purpose In Video |
|---|---|---|---|---|---|---|
| Required | `eye_closeup_main.png` | `assets/external/eye_closeup_main.png` | Part 1 Hook, Part 2 Why Iris, Part 3 Segmentation | `high resolution eye close up iris pupil`, `near infrared eye iris image`, `iris recognition eye sample`, `eye macro iris pupil clear` | A frontal or nearly frontal eye. Iris and pupil must be clear. Avoid heavy makeup, extreme reflections, strong blur, or cropped-off iris boundaries. | Main real-eye anchor. Manim overlays draw pupil boundary, iris boundary, anatomy labels, active contour, and segmentation marks on top of it. |
| Required | `eye_with_eyelashes.png` | `assets/external/eye_with_eyelashes.png` | Part 4 Normalization + Mask | `eye iris eyelashes occlusion`, `iris recognition eyelash occlusion sample`, `near infrared iris eyelashes`, `eye close up eyelashes covering iris` | Eyelashes should visibly cross or cover part of the iris. The iris should still be visible enough to understand what is being masked. | Shows why masks are needed. Used for the eyelash/noise mask and intensity-threshold explanation. |
| Required | `iris_person_A_1.png` | `assets/external/iris_person_A_1.png` | Part 6 Matching + Hamming Distance | `iris crop person A`, `iris recognition dataset cropped iris`, `near infrared iris crop subject 1`, `CASIA iris sample subject` | Cropped iris or eye image from one person/eye. Prefer clean circular iris with good texture. | Visual bridge for "Probe iris" before it becomes Code A. |
| Required | `iris_person_B_1.png` | `assets/external/iris_person_B_1.png` | Part 6 Matching + Hamming Distance | `iris crop different person`, `iris recognition dataset cropped iris subject 2`, `near infrared iris crop different subject`, `UBIRIS iris sample different person` | Different person's iris from `iris_person_A_1.png`. Try to match crop size/style so comparison feels fair. | Visual bridge for "Database iris" before it becomes Code B. |
| Optional | `iris_person_A_2.png` | `assets/external/iris_person_A_2.png` | Same-eye comparison extension, optional Part 6 or future revision | `same eye iris different capture`, `iris recognition same subject second image`, `near infrared iris same person different image`, `iris dataset same subject session` | Same eye/person as `iris_person_A_1.png`, but captured at a slightly different angle, pupil size, or illumination. | Useful if we add a same-eye vs different-eye contrast before Hamming Distance. Not required by the current scene code. |
| Optional | `airport_gate_or_scanner.png` | `assets/external/airport_gate_or_scanner.png` | Part 1 Hook, Part 8 Outro | `airport biometric gate`, `iris scanner gate`, `automated border control gate`, `biometric security checkpoint` | A clean, licensed image of a biometric gate, airport e-gate, or scanner-like corridor. Avoid movie stills, copyrighted UI screenshots, and logos if possible. | Soft background atmosphere for the hook/outro. It should stay subtle behind Manim graphics. |

## Good Source Types

Prefer sources that are easy to credit and legally safe:

| Source Type | Good For | Notes |
|---|---|---|
| Public research datasets | Iris crops, NIR-style examples, same-subject pairs | Check the license/terms before use. Many academic datasets allow research use but may restrict redistribution or commercial video use. |
| Wikimedia Commons | Eye close-ups, some biometric-gate photos | Usually easy to credit, but verify the specific license on each file. |
| Unsplash / Pexels / Pixabay | Eye close-up, airport/security atmosphere | Good for general visuals, but less likely to have clean iris-recognition-style crops. |
| Your own generated or photographed asset | Hook/background image | Use only if it still looks clear and realistic enough for the explanation. |

## Dataset Search Ideas

These are useful search terms when looking for iris examples:

```text
CASIA iris image database sample
IIT Delhi iris database sample
UBIRIS iris database sample
MMU iris database sample
near infrared iris recognition sample
iris segmentation eyelash occlusion sample
same subject iris images different session
```

Important: dataset licenses vary. If a dataset forbids redistribution or public use, do not use it in the final rendered video. You can still use it only as local/private reference if the terms allow that.

## Quality Rules

- Use PNG or JPG, then save/rename to the exact `.png` filenames listed above.
- Prefer at least `1200px` wide for full eye close-ups.
- Prefer at least `512px x 512px` for cropped iris images.
- Avoid watermarks, logos, UI screenshots, heavy compression, and extreme artistic filters.
- Keep the iris visible; the audience needs to inspect pupil, iris texture, eyelids, reflections, and eyelashes.
- If an image has a distracting background, crop it before placing it in `assets/external/`.
- Do not use copyrighted movie frames for the scanner/agent hook.

## Credit Format

For each downloaded image, fill one row in `assets/external/credits.csv`:

```csv
filename,title,creator,source_url,license,license_url,notes
eye_closeup_main.png,Example title,Creator name,https://example.com,CC BY 4.0,https://creativecommons.org/licenses/by/4.0/,Cropped to show iris and pupil
```

If you modify an image, mention the modification in `notes`, for example:

```text
cropped, resized, contrast adjusted, converted to PNG
```
