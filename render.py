import argparse
import subprocess
import sys

from config import PROJECT_ROOT


QUALITY_FLAGS = {
    "preview": "-pql",
    "low": "-ql",
    "medium": "-qm",
    "high": "-qh",
    "production": "-qk",
}

PART_SCENES = [
    (PROJECT_ROOT / "scenes" / "s00_hook.py", "IrisPart0Hook"),
    (PROJECT_ROOT / "scenes" / "s01_why_iris.py", "IrisPart1WhyIris"),
    (PROJECT_ROOT / "scenes" / "s02_segmentation.py", "IrisPart2Segmentation"),
    (PROJECT_ROOT / "scenes" / "s03_normalization_mask.py", "IrisPart3NormalizationMask"),
    (PROJECT_ROOT / "scenes" / "s04_gabor_iriscode.py", "IrisPart4GaborIrisCode"),
    (PROJECT_ROOT / "scenes" / "s05_matching_hamming.py", "IrisPart5MatchingHamming"),
    (PROJECT_ROOT / "scenes" / "s06_probability.py", "IrisPart6Probability"),
    (PROJECT_ROOT / "scenes" / "s07_outro.py", "IrisPart7Outro"),
]

SCENES = {
    "s00": PART_SCENES[0],
    "s01": PART_SCENES[1],
    "s02": PART_SCENES[2],
    "s03": PART_SCENES[3],
    "s04": PART_SCENES[4],
    "s05": PART_SCENES[5],
    "s06": PART_SCENES[6],
    "s07": PART_SCENES[7],
    "parts": PART_SCENES,
}


def run_manim(scene_file, scene_name, quality, manim_args) -> int:
    command = ["manim", str(scene_file), scene_name]
    if not any(arg.startswith("-q") or arg.startswith("-pq") for arg in manim_args):
        command.append(quality)
    command.extend(manim_args)
    print("Running:", " ".join(command))
    return subprocess.run(command, check=False).returncode


def main() -> int:
    parser = argparse.ArgumentParser(description="Render project Manim scenes.")
    parser.add_argument(
        "scene",
        nargs="?",
        default="parts",
        choices=SCENES.keys(),
        help="Scene shortcut to render. Defaults to all numbered parts.",
    )
    parser.add_argument(
        "--quality",
        choices=QUALITY_FLAGS.keys(),
        default="preview",
        help="Manim render quality, used only when no Manim -q flag is passed.",
    )
    parser.add_argument("--no-preview", action="store_true", help="Do not open the rendered video.")
    args, manim_args = parser.parse_known_args()

    quality = QUALITY_FLAGS[args.quality]
    if args.no_preview and quality.startswith("-p"):
        quality = quality.replace("-p", "-", 1)

    manim_args = ["--disable_caching" if arg == "--disable-caching" else arg for arg in manim_args]

    selected = SCENES[args.scene]
    if args.scene == "parts":
        for scene_file, scene_name in selected:
            code = run_manim(scene_file, scene_name, quality, manim_args)
            if code != 0:
                return code
        return 0

    scene_file, scene_name = selected
    return run_manim(scene_file, scene_name, quality, manim_args)


if __name__ == "__main__":
    sys.exit(main())
