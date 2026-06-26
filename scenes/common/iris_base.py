from __future__ import annotations

import random
import sys
import wave
from pathlib import Path

import numpy as np
from manim import *

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config import CYAN, FONT_BODY, FONT_CODE, FONT_TITLE, GREEN, MUTED, PURPLE, RED, TEXT, YELLOW
from scenes.common.base_scene import ProjectScene


EXTERNAL_ASSET_DIR = PROJECT_ROOT / "assets" / "external"

IMAGE_ASSETS = {
    "eye_main": EXTERNAL_ASSET_DIR / "eye_closeup_main.jpg",
    "iris_a": EXTERNAL_ASSET_DIR / "iris_person_A_1.png",
    "iris_a_2": EXTERNAL_ASSET_DIR / "iris_person_A_2.png",
    "iris_b": EXTERNAL_ASSET_DIR / "iris_person_B_1.png",
    "eye_lashes": EXTERNAL_ASSET_DIR / "eye_with_eyelashes.png",
    "scanner_gate": EXTERNAL_ASSET_DIR / "airport_gate_or_scanner.png",
}

AUDIO_ASSETS = {
    "scan": EXTERNAL_ASSET_DIR / "scan_beep.wav",
    "error": EXTERNAL_ASSET_DIR / "error_buzz.wav",
    "whoosh": EXTERNAL_ASSET_DIR / "whoosh.wav",
    "click": EXTERNAL_ASSET_DIR / "bit_click.wav",
    "pop": EXTERNAL_ASSET_DIR / "soft_pop.wav",
    "ambient": EXTERNAL_ASSET_DIR / "background_ambient.mp3",
}

PIPELINE_STAGES = [
    ("Biology", PURPLE),
    ("Geometry", CYAN),
    ("Code", YELLOW),
    ("Probability", GREEN),
    ("Identity", RED),
]


class IrisBaseScene(ProjectScene):
    """Shared timing, asset loading, and visual helpers for iris scenes."""

    def prepare_scene(self):
        random.seed(7)
        np.random.seed(7)
        self.add_background()
        self.add_optional_sound("ambient", gain=-26)

    def add_background(self):
        grid = NumberPlane(
            x_range=[-8, 8, 1],
            y_range=[-4.5, 4.5, 1],
            background_line_style={
                "stroke_color": MUTED,
                "stroke_width": 0.55,
                "stroke_opacity": 0.08,
            },
            axis_config={"stroke_opacity": 0},
        )
        dots = VGroup()
        rng = np.random.default_rng(11)
        for _ in range(90):
            dots.add(
                Dot(
                    [rng.uniform(-7.7, 7.7), rng.uniform(-4.1, 4.1), 0],
                    radius=float(rng.uniform(0.006, 0.014)),
                    color=interpolate_color(CYAN, PURPLE, float(rng.random())),
                    fill_opacity=0.16,
                )
            )
        bg = VGroup(grid, dots).set_z_index(-20)
        self.add(bg)
        self._background_group = bg

    def render_section(self, method, target_seconds: float):
        self._section_start_time = self.time
        self._section_target_seconds = target_seconds
        method()
        self._section_start_time = None
        self._section_target_seconds = None

    def voiceover_duration(self, path: Path) -> float | None:
        if not path.exists():
            return None
        try:
            with wave.open(str(path), "rb") as wav:
                rate = wav.getframerate()
                return wav.getnframes() / rate if rate > 0 else None
        except Exception:
            try:
                import av

                with av.open(str(path)) as container:
                    return float(container.duration / 1_000_000) if container.duration is not None else None
            except Exception:
                return None

    def section_duration(self, scene_key: str, fallback_seconds: float) -> float:
        paths = [
            PROJECT_ROOT / "tts" / "outputs" / f"{scene_key}.wav",
            PROJECT_ROOT / "tts" / "outputs" / f"{scene_key}_{scene_key}.wav",
        ]
        for path in paths:
            duration = self.voiceover_duration(path)
            if duration is not None:
                return duration
        return fallback_seconds

    def add_section_voiceover(self, scene_key: str):
        for path in [
            PROJECT_ROOT / "tts" / "outputs" / f"{scene_key}.wav",
            PROJECT_ROOT / "tts" / "outputs" / f"{scene_key}_{scene_key}.wav",
        ]:
            if path.exists():
                self.add_sound(str(path))
                return

    def hold_section(self, trailing_seconds: float = 0.45):
        start = getattr(self, "_section_start_time", None)
        target = getattr(self, "_section_target_seconds", None)
        if start is None or target is None:
            return
        remaining = target - (self.time - start) - trailing_seconds
        if remaining > 0:
            self.wait(remaining)

    def optional_image(self, key: str, width: float | None = None, height: float | None = None, opacity: float = 1.0):
        path = self.resolve_asset(IMAGE_ASSETS[key])
        if not path.exists():
            return None
        image = ImageMobject(str(path))
        if width is not None:
            image.set(width=width)
        if height is not None:
            image.set(height=height)
        image.set_opacity(opacity)
        return image

    def resolve_asset(self, path: Path) -> Path:
        if path.exists():
            return path
        for suffix in (".png", ".jpg", ".jpeg", ".webp"):
            candidate = path.with_suffix(suffix)
            if candidate.exists():
                return candidate
        return path

    def add_optional_sound(self, key: str, gain: float = -10):
        path = AUDIO_ASSETS[key]
        if path.exists():
            self.add_sound(str(path), gain=gain)

    def pipeline_bar(self, active_stage: int | None = None):
        nodes = VGroup()
        arrows = VGroup()
        for idx, (name, color) in enumerate(PIPELINE_STAGES):
            is_active = active_stage is not None and idx <= active_stage
            short_name = name if name != "Probability" else "Prob."
            node = VGroup(
                Circle(
                    radius=0.11,
                    color=color if is_active else MUTED,
                    fill_color=color,
                    fill_opacity=0.85 if is_active else 0.12,
                    stroke_width=2,
                ),
                Text(short_name, font=FONT_CODE, font_size=13, color=color if is_active else MUTED, disable_ligatures=True),
            ).arrange(RIGHT, buff=0.08)
            nodes.add(node)
        nodes.arrange(RIGHT, buff=0.42)
        for i in range(len(nodes) - 1):
            arrows.add(
                Arrow(
                    nodes[i].get_right(),
                    nodes[i + 1].get_left(),
                    buff=0.12,
                    stroke_width=2,
                    max_tip_length_to_length_ratio=0.18,
                    color=PIPELINE_STAGES[i][1] if active_stage is not None and i < active_stage else MUTED,
                )
            )
        group = VGroup(nodes, arrows)
        group.scale(0.82)
        group.to_edge(UP, buff=0.22)
        return group

    def section_label(self, text: str, active_stage: int | None = None):
        bar = self.pipeline_bar(active_stage)
        self.play(FadeIn(bar, shift=DOWN * 0.08), run_time=0.35)
        return VGroup(bar)

    def idea_caption(self, text: str, color=YELLOW):
        box = self.soft_box(8.8, 0.62, color=color, fill_opacity=0.055, stroke_opacity=0.65)
        caption = Text(text, font=FONT_TITLE, font_size=27, color=TEXT, weight=BOLD, disable_ligatures=True)
        self.fit_to_box(caption, 8.25, 0.36).move_to(box)
        group = VGroup(box, caption)
        group.to_edge(DOWN, buff=0.38)
        return group
