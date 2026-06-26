from __future__ import annotations

import random
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *

from config import BLUE, CYAN, FONT_BODY, FONT_CODE, FONT_TITLE, GREEN, MUTED, PURPLE, RED, TEXT, YELLOW
from scenes.common.iris_base import IrisBaseScene
from utils.animation_helpers import make_eye, make_iris_strip


def histogram_panel():
    frame = RoundedRectangle(width=2.45, height=1.55, corner_radius=0.1, color=WHITE, stroke_opacity=0.35)
    bars = VGroup()
    heights = [0.85, 0.68, 0.52, 0.45, 0.38, 0.28, 0.18, 0.12]
    for i, h in enumerate(heights):
        bar = Rectangle(width=0.18, height=h, color=CYAN, fill_opacity=0.65, stroke_width=0)
        bar.align_to(frame, DOWN).shift(UP * 0.18 + LEFT * 0.85 + RIGHT * i * 0.24)
        bars.add(bar)
    threshold = Line(DOWN * 0.58, UP * 0.58, color=YELLOW, stroke_width=3).move_to(frame.get_center() + LEFT * 0.35)
    label = Text("threshold", font=FONT_BODY, font_size=14, color=MUTED, disable_ligatures=True).next_to(frame, DOWN, buff=0.08)
    return VGroup(frame, bars, label, threshold)


def play_part_4(self):
    target = getattr(self, "_section_target_seconds", 110) or 110
    pace = max(0.72, target / 60)

    def rt(seconds: float) -> float:
        return seconds * pace

    def pause(seconds: float):
        self.wait(seconds * pace)

    label = self.section_label("STEP 2: NORMALIZATION + MASK", active_stage=1)

    annulus = Annulus(inner_radius=0.55, outer_radius=1.45, color=BLUE, fill_opacity=0.55, stroke_width=2)
    annulus.move_to(LEFT * 4.4 + UP * 0.6)
    pupil = Circle(radius=0.55, color=BLACK, fill_opacity=1).move_to(annulus)
    eye_ring = VGroup(annulus, pupil)
    self.play(FadeIn(eye_ring), run_time=rt(0.55))
    intro = Text("From a curved iris to a flat signal", font=FONT_TITLE, font_size=32, color=TEXT, weight=BOLD, disable_ligatures=True)
    intro.to_edge(UP, buff=0.72)
    self.play(Write(intro), run_time=rt(0.55))
    rectangle_prompt = Text("Can I turn you into a rectangle?", font=FONT_BODY, font_size=24, color=YELLOW, disable_ligatures=True)
    rectangle_prompt.next_to(intro, DOWN, buff=0.32)
    self.play(FadeIn(rectangle_prompt, shift=UP * 0.08), run_time=rt(0.45))
    pause(3.3)

    slices = VGroup()
    rects = VGroup()
    n = 18
    for i in range(n):
        sector = AnnularSector(
            inner_radius=0.55,
            outer_radius=1.45,
            angle=TAU / n * 0.86,
            start_angle=i * TAU / n,
            color=interpolate_color(BLUE, PURPLE, i / n),
            fill_opacity=0.65,
            stroke_width=0.8,
        ).move_to(annulus)
        slices.add(sector)
        rect = Rectangle(width=6.6 / n, height=1.35, color=sector.get_color(), fill_color=sector.get_color(), fill_opacity=0.7, stroke_width=0.7)
        rect.move_to(RIGHT * 2.25 + UP * 0.6 + LEFT * 3.3 + RIGHT * (i + 0.5) * 6.6 / n)
        rects.add(rect)
    self.play(FadeIn(slices), run_time=rt(0.4))
    self.add_optional_sound("whoosh", gain=-12)
    self.play(TransformFromCopy(slices, rects), run_time=rt(1.1))
    strip_outline = RoundedRectangle(width=6.8, height=1.48, corner_radius=0.08, color=WHITE, stroke_opacity=0.5)
    strip_outline.move_to(rects)
    mapping = Text("Unwrap the ring", font=FONT_TITLE, font_size=28, color=YELLOW, weight=BOLD, disable_ligatures=True).next_to(strip_outline, DOWN, buff=0.25)
    formula = MathTex(r"I(x,y)\;\longrightarrow\;I(r,\theta)", font_size=40, color=TEXT).next_to(mapping, DOWN, buff=0.22)
    r_arrow = Arrow(annulus.get_center(), annulus.get_center() + RIGHT * 1.25 + UP * 0.2, buff=0.04, color=GREEN, stroke_width=3)
    r_label = MathTex("r", font_size=36, color=GREEN).next_to(r_arrow, UP, buff=0.08)
    theta_arc = Arc(radius=1.72, start_angle=0.1, angle=0.9, color=YELLOW, stroke_width=3).move_to(annulus)
    theta_label = MathTex(r"\theta", font_size=36, color=YELLOW).move_to(annulus.get_center() + RIGHT * 1.35 + UP * 0.72)
    self.play(Create(strip_outline), Write(mapping), Write(formula), run_time=rt(0.75))
    self.play(GrowArrow(r_arrow), FadeIn(r_label), Create(theta_arc), FadeIn(theta_label), run_time=rt(0.55))
    pause(6.2)

    small_pupil = Circle(radius=0.38, color=BLACK, fill_opacity=1).move_to(annulus)
    large_pupil = Circle(radius=0.77, color=BLACK, fill_opacity=1).move_to(annulus)
    invariant = Text("same iris, changing pupil", font=FONT_TITLE, font_size=24, color=GREEN, disable_ligatures=True).to_edge(DOWN, buff=0.65)
    self.play(Transform(pupil, small_pupil), run_time=rt(0.4))
    self.play(Transform(pupil, large_pupil), run_time=rt(0.4))
    self.play(Transform(pupil, Circle(radius=0.55, color=BLACK, fill_opacity=1).move_to(annulus)), FadeIn(invariant), run_time=rt(0.5))
    pause(5.0)
    self.play(
        FadeOut(eye_ring),
        FadeOut(slices),
        FadeOut(rects),
        FadeOut(strip_outline),
        FadeOut(mapping),
        FadeOut(formula),
        FadeOut(rectangle_prompt),
        FadeOut(r_arrow),
        FadeOut(r_label),
        FadeOut(theta_arc),
        FadeOut(theta_label),
        FadeOut(invariant),
        run_time=rt(0.4),
    )

    off_axis = make_eye(width=4.2, height=1.75, iris_radius=0.58, pupil_radius=0.25, iris_color=PURPLE)
    off_axis.scale([0.75, 1.0, 1.0])
    off_axis.move_to(LEFT * 4.35 + DOWN * 0.55)
    off_axis_detail = VGroup(off_axis[1], off_axis[2], off_axis[3], off_axis[4])
    off_axis_detail.stretch(0.62, dim=0).shift(RIGHT * 0.34)
    off_axis_label = Text("off-axis capture", font=FONT_BODY, font_size=20, color=MUTED, disable_ligatures=True)
    off_axis_label.next_to(off_axis, DOWN, buff=0.2)
    gaze_panel = RoundedRectangle(width=5.15, height=2.9, corner_radius=0.12, color=CYAN, stroke_opacity=0.38, fill_color="#0B1220", fill_opacity=0.72)
    gaze_panel.move_to(RIGHT * 0.45 + DOWN * 0.42)
    panel_title_left = Text("circle in 3D", font=FONT_BODY, font_size=20, color=GREEN, disable_ligatures=True)
    panel_title_right = Text("ellipse in image", font=FONT_BODY, font_size=20, color=YELLOW, disable_ligatures=True)
    panel_title_arrow = Arrow(LEFT * 0.38, RIGHT * 0.38, color=MUTED, stroke_width=2.2, buff=0)
    panel_title = VGroup(panel_title_left, panel_title_arrow, panel_title_right)
    panel_title.arrange(RIGHT, buff=0.22)
    self.fit_to_box(panel_title, 4.55, 0.28).move_to(gaze_panel.get_center() + UP * 1.16)
    circle_3d = Circle(radius=0.34, color=GREEN, stroke_width=3).move_to(gaze_panel.get_center() + LEFT * 1.38 + UP * 0.54)
    ellipse_img = Ellipse(width=1.12, height=0.54, color=YELLOW, stroke_width=3).move_to(gaze_panel.get_center() + RIGHT * 1.02 + UP * 0.54)
    shape_arrow = Arrow(circle_3d.get_right(), ellipse_img.get_left(), color=MUTED, stroke_width=2.2, buff=0.12)
    coeff_labels = VGroup(
        MathTex("a", font_size=22, color=TEXT).next_to(ellipse_img, UP, buff=0.05),
        MathTex("b", font_size=22, color=TEXT).next_to(ellipse_img, RIGHT, buff=0.08),
        MathTex("c", font_size=22, color=TEXT).next_to(ellipse_img, DOWN, buff=0.02),
        MathTex("d", font_size=22, color=TEXT).next_to(ellipse_img, LEFT, buff=0.08),
    )
    theta_formula = MathTex(r"\theta=\frac{1}{2}\arctan\!\frac{a-d}{-b-c}", font_size=28, color=CYAN)
    theta_formula.move_to(gaze_panel.get_center() + DOWN * 0.42)
    gaze_text = Text("estimate gaze, then correct", font=FONT_CODE, font_size=19, color=CYAN, disable_ligatures=True)
    self.fit_to_box(gaze_text, 4.4, 0.28).move_to(gaze_panel.get_center() + DOWN * 1.12)
    gaze_group = VGroup(gaze_panel, panel_title, circle_3d, ellipse_img, shape_arrow, coeff_labels, theta_formula, gaze_text)
    arrow = Arrow(off_axis.get_right(), gaze_panel.get_left(), color=CYAN, stroke_width=3)
    corrected = make_eye(width=4.2, height=1.75, iris_radius=0.58, pupil_radius=0.25, iris_color=PURPLE)
    corrected.move_to(RIGHT * 4.75 + DOWN * 0.55)
    corrected_label = Text("corrected frontal view", font=FONT_BODY, font_size=20, color=GREEN, disable_ligatures=True)
    corrected_label.next_to(corrected, DOWN, buff=0.2)
    correction_arrow = Arrow(gaze_panel.get_right(), corrected.get_left(), color=GREEN, stroke_width=3, buff=0.14)
    self.play(FadeIn(off_axis), FadeIn(off_axis_label), Create(arrow), FadeIn(gaze_group[0:5]), run_time=rt(0.65))
    self.play(FadeIn(coeff_labels), Write(theta_formula), FadeIn(gaze_text), run_time=rt(0.65))
    self.play(Create(correction_arrow), FadeIn(corrected), FadeIn(corrected_label), run_time=rt(0.65))
    pause(5.9)

    eyelash_image = self.optional_image("eye_lashes", width=6.9, opacity=0.55)
    mask_strip_pos = LEFT * 2.0 + UP * 1.66
    if eyelash_image is not None:
        strip = Group(eyelash_image)
        strip.move_to(mask_strip_pos)
    else:
        strip = make_iris_strip(width=7.0, height=1.25)
        strip.move_to(mask_strip_pos)
    lashes = VGroup(
        *[
            Rectangle(width=0.12, height=random.uniform(0.45, 1.1), color=BLACK, fill_opacity=0.9, stroke_opacity=0)
            .move_to(strip.get_center() + LEFT * 3.0 + RIGHT * i * 0.25 + UP * random.uniform(-0.15, 0.2))
            for i in range(10)
        ]
    )
    histogram = histogram_panel().move_to(RIGHT * 4.65 + UP * 2.35)
    mask = VGroup(
        *[
            Rectangle(width=0.22, height=1.25, color=YELLOW, fill_opacity=0.34, stroke_opacity=0)
            .move_to(strip.get_center() + LEFT * 3.0 + RIGHT * i * 0.25)
            for i in range(10)
        ]
    )
    self.play(
        FadeOut(intro),
        FadeOut(off_axis),
        FadeOut(off_axis_label),
        FadeOut(corrected),
        FadeOut(corrected_label),
        FadeOut(arrow),
        FadeOut(correction_arrow),
        FadeOut(gaze_group),
        run_time=rt(0.45),
    )
    self.play(FadeIn(strip), FadeIn(lashes), FadeIn(histogram), run_time=rt(0.7))
    pause(4.4)
    self.play(FadeIn(mask), histogram[-1].animate.set_color(RED), run_time=rt(0.55))
    self.add_optional_sound("pop", gain=-14)
    note = self.idea_caption("Do not trust every pixel", color=YELLOW)
    self.play(Write(note), run_time=rt(0.5))
    pause(2.0)
    summary_specs = [
        ("segmented iris", GREEN),
        ("normalized strip", CYAN),
        ("mask: ignore suspicious pixels", YELLOW),
    ]
    summary_items = VGroup()
    for text, color in summary_specs:
        box = self.soft_box(3.25, 0.48, color=color, fill_opacity=0.065, stroke_opacity=0.72)
        item = Text(text, font=FONT_TITLE, font_size=19, color=color, weight=BOLD, disable_ligatures=True)
        self.fit_to_box(item, 2.86, 0.24).move_to(box)
        summary_items.add(VGroup(box, item))
    summary_items.arrange(DOWN, buff=0.14).to_edge(RIGHT, buff=0.62).shift(DOWN * 0.72)
    ready = Text("ready to become code", font=FONT_CODE, font_size=21, color=TEXT, disable_ligatures=True)
    ready.next_to(summary_items, DOWN, buff=0.22)
    self.play(FadeIn(summary_items, shift=LEFT * 0.08), FadeIn(ready, shift=UP * 0.08), run_time=rt(0.7))
    pause(1.1)
    self.hold_section()
    self.clear_scene()


class IrisPart3NormalizationMask(IrisBaseScene):
    """3:45-5:35 - Normalization, off-axis correction, and mask."""

    def construct(self):
        self.prepare_scene()
        self.add_section_voiceover("s03_normalization_mask")
        self.render_section(lambda: play_part_4(self), self.section_duration("s03_normalization_mask", 110))
