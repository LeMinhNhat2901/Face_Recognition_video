from __future__ import annotations

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *

from config import BLUE, CYAN, FONT_BODY, FONT_CODE, FONT_TITLE, GREEN, MUTED, PURPLE, RED, TEXT, YELLOW
from scenes.common.iris_base import IrisBaseScene
from utils.animation_helpers import make_eye


def play_part_8(self):
    target = getattr(self, "_section_target_seconds", 67) or 67
    pace = max(0.72, target / 60)

    def rt(seconds: float) -> float:
        return seconds * pace

    def pause(seconds: float):
        self.wait(seconds * pace)

    label = self.section_label("OUTRO", active_stage=4)

    # 1. PIPELINE
    steps_texts = [
        Text("eye image", font=FONT_BODY, font_size=22, color=TEXT, disable_ligatures=True),
        Text("segmentation", font=FONT_BODY, font_size=22, color=CYAN, disable_ligatures=True),
        Text("normalized strip", font=FONT_BODY, font_size=22, color=BLUE, disable_ligatures=True),
        Text("mask", font=FONT_BODY, font_size=22, color=YELLOW, disable_ligatures=True),
        Text("IrisCode", font=FONT_BODY, font_size=22, color=PURPLE, disable_ligatures=True),
        Text("Hamming dist", font=FONT_BODY, font_size=22, color=GREEN, disable_ligatures=True),
        Text("decision", font=FONT_BODY, font_size=22, color=RED, disable_ligatures=True),
    ]
    items = []
    for i, t in enumerate(steps_texts):
        items.append(t)
        if i < len(steps_texts) - 1:
            items.append(MathTex(r"\rightarrow", color=MUTED, font_size=24))
    
    steps = VGroup(*items).arrange(RIGHT, buff=0.2)
    steps.scale(0.85).move_to(UP * 2.55)

    story = Text("one long translation", font=FONT_TITLE, font_size=38, color=TEXT, weight=BOLD, disable_ligatures=True)
    story.move_to(UP * 1.5)

    self.play(Write(story), run_time=rt(0.65))
    self.play(LaggedStartMap(FadeIn, steps, lag_ratio=0.08), run_time=rt(1.5))
    pause(13.0)

    # 2. PROBABILITY
    probability_box = self.soft_box(7.8, 1.36, color=YELLOW, fill_opacity=0.055, stroke_opacity=0.72)
    random_line = Text("random similarity?", font=FONT_BODY, font_size=26, color=RED, disable_ligatures=True)
    meaningful_line = Text("or meaningful similarity?", font=FONT_BODY, font_size=26, color=GREEN, disable_ligatures=True)
    probability_lines = VGroup(random_line, meaningful_line).arrange(RIGHT, buff=0.55)
    self.fit_to_box(probability_lines, 7.1, 0.34).move_to(probability_box)
    probability_card = VGroup(probability_box, probability_lines).move_to(ORIGIN)
    
    self.play(FadeIn(probability_card, shift=UP * 0.08), run_time=rt(0.6))
    pause(4.5)

    # 3. TRANSLATION (Biology -> Geometry...)
    t_texts = [
        Text("biology", font=FONT_TITLE, font_size=26, color=PURPLE, weight=BOLD, disable_ligatures=True),
        Text("geometry", font=FONT_TITLE, font_size=26, color=CYAN, weight=BOLD, disable_ligatures=True),
        Text("code", font=FONT_TITLE, font_size=26, color=YELLOW, weight=BOLD, disable_ligatures=True),
        Text("probability", font=FONT_TITLE, font_size=26, color=GREEN, weight=BOLD, disable_ligatures=True),
        Text("identity", font=FONT_TITLE, font_size=26, color=RED, weight=BOLD, disable_ligatures=True),
    ]
    t_items = []
    for i, t in enumerate(t_texts):
        t_items.append(t)
        if i < len(t_texts) - 1:
            t_items.append(MathTex(r"\rightarrow", color=MUTED, font_size=30))
    translation = VGroup(*t_items).arrange(RIGHT, buff=0.25).move_to(DOWN * 1.5)

    self.play(LaggedStartMap(FadeIn, translation, lag_ratio=0.15), run_time=rt(1.0))
    pause(4.5)

    # 4. BIOLOGY MEETS MATH
    self.play(FadeOut(probability_card), FadeOut(translation), FadeOut(story), run_time=rt(0.5))
    
    eye = make_eye(width=4.4, height=1.75, iris_radius=0.55, pupil_radius=0.24, iris_color=BLUE).move_to(LEFT * 3.5 + UP * 0.5)
    token = RoundedRectangle(width=2.1, height=2.1, corner_radius=0.2, color=CYAN, fill_color="#0F1A28", fill_opacity=1)
    token_eye = make_eye(width=1.65, height=0.7, iris_radius=0.22, pupil_radius=0.09, iris_color=CYAN).move_to(token)
    token_label = Text("ID", font=FONT_CODE, font_size=34, color=TEXT, disable_ligatures=True).next_to(token_eye, DOWN, buff=0.18)
    token_group = VGroup(token, token_eye, token_label).move_to(RIGHT * 3.5 + UP * 0.5)
    
    self.play(FadeIn(eye), run_time=rt(0.55))
    self.play(TransformFromCopy(eye, token_group), run_time=rt(0.85))
    
    identity = Text("biology meets mathematics", font=FONT_TITLE, font_size=32, color=YELLOW, weight=BOLD, disable_ligatures=True)
    identity.move_to(DOWN * 1.2)
    self.play(FadeIn(identity, shift=UP * 0.08), run_time=rt(0.55))
    pause(4.0)

    # 5. STOP AND STARE
    gate_left = RoundedRectangle(width=0.3, height=2.8, corner_radius=0.1, color=CYAN, fill_color="#0F1A28", fill_opacity=1)
    gate_right = RoundedRectangle(width=0.3, height=2.8, corner_radius=0.1, color=CYAN, fill_color="#0F1A28", fill_opacity=1)
    gate_left.move_to(RIGHT * 3.2 + DOWN * 0.3)
    gate_right.move_to(RIGHT * 4.8 + DOWN * 0.3)
    scan_area = Rectangle(width=1.6, height=2.8, fill_color=CYAN, fill_opacity=0.08, stroke_width=0)
    scan_area.move_to(RIGHT * 4.0 + DOWN * 0.3)
    corridor = VGroup(scan_area, gate_left, gate_right)

    person_head = Circle(radius=0.35, fill_color=WHITE, fill_opacity=0.9, stroke_width=0)
    person_head.move_to(UP * 0.45)
    person_body = Arc(radius=0.6, start_angle=0, angle=PI, fill_color=WHITE, fill_opacity=0.9, stroke_width=0)
    person_body.move_to(DOWN * 0.2)
    person = VGroup(person_body, person_head).move_to(LEFT * 3.5 + DOWN * 0.5)

    interface = VGroup(
        Text("stop and stare", font=FONT_TITLE, font_size=28, color=MUTED, disable_ligatures=True),
        Text("iris on the move", font=FONT_TITLE, font_size=32, color=CYAN, weight=BOLD, disable_ligatures=True),
    ).arrange(DOWN, buff=0.16).to_edge(DOWN, buff=0.55)

    self.play(
        FadeOut(eye), FadeOut(identity),
        FadeIn(interface), FadeIn(corridor), FadeIn(person),
        token_group.animate.move_to(LEFT * 3.5 + UP * 1.4).scale(0.4),
        run_time=rt(0.8),
    )
    pause(1.0)
    
    self.play(
        person.animate.move_to(RIGHT * 4.0 + DOWN * 0.5),
        token_group.animate.move_to(RIGHT * 4.0 + UP * 1.4),
        run_time=rt(1.2),
        rate_func=linear
    )
    scan_flash = scan_area.copy().set_fill(GREEN, opacity=0.35)
    self.add(scan_flash)
    self.play(
        person.animate.move_to(RIGHT * 7.5 + DOWN * 0.5),
        token_group.animate.move_to(RIGHT * 7.5 + UP * 1.4),
        FadeOut(scan_flash, run_time=rt(0.8)),
        run_time=rt(1.2),
        rate_func=linear
    )
    pause(6.2)

    # 6. CAMERA CARD
    camera_box = self.soft_box(7.7, 1.25, color=CYAN, fill_opacity=0.055, stroke_opacity=0.68)
    camera_joke = Text("It probably does not know what you are thinking.", font=FONT_BODY, font_size=25, color=TEXT, disable_ligatures=True)
    self.fit_to_box(camera_joke, 7.1, 0.34).move_to(camera_box)
    camera_card = VGroup(camera_box, camera_joke).move_to(UP * 1.15)
    own_eye = Text("But it may know whether that eye is yours.", font=FONT_TITLE, font_size=30, color=YELLOW, weight=BOLD, disable_ligatures=True)
    self.fit_to_box(own_eye, 7.5, 0.38).next_to(camera_card, DOWN, buff=0.28)
    
    self.play(
        FadeOut(interface), FadeOut(corridor), FadeOut(person), FadeOut(token_group),
        FadeIn(camera_card, shift=DOWN * 0.08),
        run_time=rt(0.7),
    )
    pause(2.5)
    self.play(FadeIn(own_eye, shift=UP * 0.08), run_time=rt(0.7))
    pause(4.0)

    # 7. FINALE
    finale = Text("Iris on the move", font=FONT_TITLE, font_size=48, color=CYAN, weight=BOLD, disable_ligatures=True)
    subtitle = Text("biology  |  geometry  |  code  |  probability  |  identity", font=FONT_CODE, font_size=23, color=MUTED, disable_ligatures=True)
    thanks = Text("Thank you for watching.", font=FONT_BODY, font_size=25, color=TEXT, disable_ligatures=True)
    VGroup(finale, subtitle).arrange(DOWN, buff=0.2).move_to(ORIGIN + DOWN * 0.2)
    thanks.next_to(subtitle, DOWN, buff=0.32)
    
    self.play(
        FadeOut(camera_card), FadeOut(own_eye),
        FadeIn(finale), FadeIn(subtitle), FadeIn(thanks),
        run_time=rt(0.85),
    )
    pause(4.2)
    self.hold_section(trailing_seconds=0.65)
    self.play(FadeOut(finale), FadeOut(subtitle), FadeOut(thanks), FadeOut(steps), FadeOut(label), run_time=rt(0.65))


class IrisPart7Outro(IrisBaseScene):
    """9:40-10:00 - Outro."""

    def construct(self):
        self.prepare_scene()
        self.add_section_voiceover("s07_outro")
        self.render_section(lambda: play_part_8(self), self.section_duration("s07_outro", 20))
