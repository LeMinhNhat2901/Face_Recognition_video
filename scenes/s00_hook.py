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
from utils.animation_helpers import make_eye


def play_part_1(self):
    target = getattr(self, "_section_target_seconds", 60) or 60
    pace = max(0.72, target / 60)

    def rt(seconds: float) -> float:
        return seconds * pace

    def pause(seconds: float):
        self.wait(seconds * pace)

    label = self.section_label("THE HOOK", active_stage=None)

    scanner_bg = self.optional_image("scanner_gate", width=16, opacity=0.22)
    if scanner_bg is not None:
        self.add(scanner_bg)

    def make_agent():
        stroke = 7
        face_color = ManimColor("#080A0F")
        head = Circle(radius=0.22, color=TEXT, fill_color=TEXT, fill_opacity=1, stroke_width=2.4)
        head.move_to(UP * 0.58)
        eyes = VGroup(
            Dot(head.get_center() + LEFT * 0.07 + UP * 0.045, radius=0.018, color=face_color),
            Dot(head.get_center() + RIGHT * 0.07 + UP * 0.045, radius=0.018, color=face_color),
        )
        smile = Arc(radius=0.075, start_angle=205 * DEGREES, angle=130 * DEGREES, color=face_color, stroke_width=2.2)
        smile.move_to(head.get_center() + DOWN * 0.035)
        neck = Line(UP * 0.34, UP * 0.18, color=TEXT, stroke_width=stroke)
        torso = Line(UP * 0.18, DOWN * 0.66, color=TEXT, stroke_width=stroke)
        arms = VGroup(
            Line(UP * 0.02, LEFT * 0.38 + DOWN * 0.34, color=TEXT, stroke_width=stroke * 0.78),
            Line(UP * 0.0, RIGHT * 0.42 + DOWN * 0.28, color=TEXT, stroke_width=stroke * 0.78),
        )
        legs = VGroup(
            Line(DOWN * 0.66, LEFT * 0.34 + DOWN * 1.28, color=TEXT, stroke_width=stroke * 0.86),
            Line(DOWN * 0.66, RIGHT * 0.42 + DOWN * 1.24, color=TEXT, stroke_width=stroke * 0.86),
        )
        feet = VGroup(
            Line(LEFT * 0.34 + DOWN * 1.28, LEFT * 0.56 + DOWN * 1.28, color=TEXT, stroke_width=stroke * 0.62),
            Line(RIGHT * 0.42 + DOWN * 1.24, RIGHT * 0.64 + DOWN * 1.24, color=TEXT, stroke_width=stroke * 0.62),
        )
        return VGroup(head, eyes, smile, neck, torso, arms, legs, feet).scale(1.24)

    def make_scanner_kiosk():
        post = RoundedRectangle(width=0.62, height=2.7, corner_radius=0.12, color=CYAN, fill_color="#0B1220", fill_opacity=0.92, stroke_width=2.4)
        screen = RoundedRectangle(width=0.88, height=0.72, corner_radius=0.08, color=CYAN, fill_color="#06151E", fill_opacity=1, stroke_width=2.6)
        screen.move_to(post.get_top() + UP * 0.18)
        lens = Circle(radius=0.18, color=GREEN, fill_color=GREEN, fill_opacity=0.55, stroke_width=2.2).move_to(screen)
        lens_ring = Circle(radius=0.29, color=CYAN, stroke_width=1.5).move_to(screen)
        base = RoundedRectangle(width=1.06, height=0.28, corner_radius=0.06, color=MUTED, fill_color="#0B1220", fill_opacity=0.95, stroke_width=1.7)
        base.next_to(post, DOWN, buff=0.02)
        return VGroup(post, screen, lens_ring, lens, base)

    external_eye = self.optional_image("eye_main", width=5.8)
    if external_eye is not None:
        eye = Group(external_eye)
        eye.move_to(LEFT * 2.25 + UP * 0.15)
    else:
        eye = make_eye(width=5.6, height=2.2, iris_radius=0.75, pupil_radius=0.28, iris_color=BLUE)
        eye.set_stroke(WHITE, opacity=0.85)
        eye.scale(1.05).move_to(LEFT * 2.25 + UP * 0.15)

    door_left = Rectangle(width=2.2, height=5.7, color=CYAN, stroke_width=2, fill_color="#0D1724", fill_opacity=0.88)
    door_right = door_left.copy()
    door_pair = VGroup(door_left, door_right).arrange(RIGHT, buff=0.04).move_to(RIGHT * 4.75 + DOWN * 0.08)
    seam = Line(door_pair.get_top(), door_pair.get_bottom(), color=MUTED, stroke_opacity=0.55)
    access = Text("LOCKED", font=FONT_CODE, font_size=24, color=RED, disable_ligatures=True)
    access.move_to(door_pair.get_center() + DOWN * 2.05)
    door = VGroup(door_pair, seam, access)

    floor = Line(LEFT * 7.3 + DOWN * 3.15, RIGHT * 7.35 + DOWN * 3.15, color=MUTED, stroke_width=2).set_opacity(0.35)
    scanner = make_scanner_kiosk().move_to(RIGHT * 1.72 + DOWN * 1.63)
    scanner_label = Text("IRIS SCAN", font=FONT_CODE, font_size=18, color=CYAN, disable_ligatures=True)
    scanner_label.next_to(scanner, DOWN, buff=0.16)
    agent = make_agent().move_to(LEFT * 5.6 + DOWN * 2.05)
    walk_shadow = Ellipse(width=1.1, height=0.17, color=BLACK, fill_color=BLACK, fill_opacity=0.32, stroke_opacity=0)
    walk_shadow.move_to(agent.get_bottom() + UP * 0.03)

    scan_width = max(6.2, eye.width * 1.08)
    scan_line = Line(LEFT * scan_width / 2, RIGHT * scan_width / 2, color=RED, stroke_width=7)
    scan_line.set_glow_factor(0.4)
    scan_line.move_to(eye.get_center() + UP * (eye.height * 0.46))

    beep = VGroup(
        Dot(LEFT * 0.38, color=RED),
        Dot(ORIGIN, color=RED),
        Dot(RIGHT * 0.38, color=RED),
    ).next_to(eye, DOWN, buff=0.42)

    self.play(FadeIn(floor), FadeIn(door, shift=LEFT * 0.12), FadeIn(scanner, shift=UP * 0.12), FadeIn(scanner_label), run_time=rt(0.85))
    self.play(FadeIn(agent, shift=RIGHT * 0.25), FadeIn(walk_shadow), run_time=rt(0.45))
    self.play(
        agent.animate.move_to(LEFT * 0.05 + DOWN * 2.05),
        walk_shadow.animate.move_to(LEFT * 0.05 + DOWN * 3.12),
        run_time=rt(1.35),
        rate_func=smooth,
    )
    scanner_focus = SurroundingRectangle(scanner[1], color=GREEN, buff=0.08, corner_radius=0.08, stroke_width=3)
    face_beam = VGroup(
        Line(scanner[1].get_left() + LEFT * 0.02, agent.get_center() + UP * 0.9 + RIGHT * 0.15, color=GREEN, stroke_width=2.2),
        Line(scanner[1].get_left() + DOWN * 0.18, agent.get_center() + UP * 0.55 + RIGHT * 0.2, color=GREEN, stroke_width=1.6),
    ).set_opacity(0.72)
    self.play(
        agent.animate.shift(RIGHT * 0.34 + UP * 0.02).rotate(-0.045),
        Create(scanner_focus),
        FadeIn(face_beam),
        run_time=rt(0.65),
    )
    if external_eye is not None:
        self.play(
            FadeOut(agent),
            FadeOut(walk_shadow),
            FadeOut(face_beam),
            FadeOut(scanner_focus),
            scanner.animate.scale(0.88).to_edge(RIGHT, buff=1.05).shift(DOWN * 0.15),
            scanner_label.animate.next_to(scanner, DOWN, buff=0.16),
            FadeIn(eye, scale=1.02),
            run_time=rt(0.85),
        )
    else:
        self.play(
            FadeOut(agent),
            FadeOut(walk_shadow),
            FadeOut(face_beam),
            FadeOut(scanner_focus),
            scanner.animate.scale(0.88).to_edge(RIGHT, buff=1.05).shift(DOWN * 0.15),
            scanner_label.animate.next_to(scanner, DOWN, buff=0.16),
            Create(eye),
            run_time=rt(0.85),
        )
    self.add_optional_sound("scan", gain=-8)
    self.play(
        LaggedStart(*[Flash(dot, color=RED, flash_radius=0.35) for dot in beep], lag_ratio=0.2),
        scanner[3].animate.set_fill(GREEN, opacity=0.95),
        run_time=rt(0.7),
    )
    self.play(scan_line.animate.move_to(eye.get_center() + DOWN * (eye.height * 0.46)), run_time=rt(0.9), rate_func=linear)
    flash = Rectangle(width=16, height=9, color=WHITE, fill_opacity=0.16, stroke_opacity=0)
    self.play(FadeIn(flash), run_time=rt(0.08))
    self.play(
        FadeOut(flash),
        door_left.animate.shift(LEFT * 0.72),
        door_right.animate.shift(RIGHT * 0.72),
        access.animate.become(Text("OPEN", font=FONT_CODE, font_size=24, color=GREEN, disable_ligatures=True).move_to(access)),
        run_time=rt(0.72),
    )
    pause(2.1)

    myth_card = self.soft_box(6.3, 1.65, color=RED, fill_opacity=0.07, stroke_opacity=0.8)
    myth_title = Text("Hollywood scan", font=FONT_TITLE, font_size=34, color=TEXT, weight=BOLD, disable_ligatures=True)
    myth_sub = Text("dramatic red laser", font=FONT_BODY, font_size=24, color=MUTED, disable_ligatures=True)
    myth_text = VGroup(myth_title, myth_sub).arrange(DOWN, buff=0.16).move_to(myth_card)
    slash = Line(myth_card.get_corner(DL) + UP * 0.12, myth_card.get_corner(UR) + DOWN * 0.12, color=RED, stroke_width=7)
    myth = VGroup(myth_card, myth_text)
    self.add_optional_sound("error", gain=-8)
    self.play(
        FadeOut(scan_line),
        FadeOut(scanner),
        FadeOut(scanner_label),
        FadeOut(floor),
        FadeOut(door),
        eye.animate.scale(0.72).to_edge(LEFT, buff=0.85).shift(UP * 0.88),
        FadeIn(myth, scale=1.04),
        run_time=rt(0.85),
    )
    self.play(Create(slash), run_time=rt(0.55))
    pause(4.2)

    math_caption = Text("What opens the door is mathematics.", font=FONT_TITLE, font_size=34, color=TEXT, weight=BOLD, disable_ligatures=True)
    math_caption.move_to(UP * 2.25)
    pipeline_nodes = VGroup()
    pipeline_specs = [
        ("Biology", PURPLE),
        ("Geometry", CYAN),
        ("Signal", BLUE),
        ("Bits", YELLOW),
        ("Probability", GREEN),
    ]
    for name, color in pipeline_specs:
        box = self.soft_box(1.9, 0.66, color=color, fill_opacity=0.07, stroke_opacity=0.85)
        txt = Text(name, font=FONT_TITLE, font_size=22, color=TEXT, weight=BOLD, disable_ligatures=True)
        self.fit_to_box(txt, 1.54, 0.3).move_to(box)
        pipeline_nodes.add(VGroup(box, txt))
    pipeline_nodes.arrange(RIGHT, buff=0.18).move_to(DOWN * 0.62 + RIGHT * 2.05)
    arrows = VGroup()
    for left, right in zip(pipeline_nodes[:-1], pipeline_nodes[1:]):
        arrows.add(Arrow(left.get_right(), right.get_left(), buff=0.05, color=MUTED, stroke_width=2, max_tip_length_to_length_ratio=0.16))
    pipeline = VGroup(pipeline_nodes, arrows)
    self.play(FadeOut(myth), FadeOut(slash), run_time=rt(0.45))
    self.play(
        Write(math_caption),
        LaggedStart(*[FadeIn(node, shift=UP * 0.12) for node in pipeline_nodes], lag_ratio=0.12),
        Create(arrows),
        run_time=rt(1.15),
    )
    pause(1.6)
    pulse_ring = Circle(radius=0.9, color=CYAN, stroke_width=4).move_to(eye.get_center())
    self.play(Create(pulse_ring), eye.animate.scale(1.05), run_time=rt(0.55))
    self.play(
        pulse_ring.animate.move_to(pipeline_nodes[0].get_center()).scale(0.35).set_opacity(0.15),
        run_time=rt(0.65),
    )
    for idx, node in enumerate(pipeline_nodes):
        glow = SurroundingRectangle(node, color=pipeline_specs[idx][1], buff=0.08, corner_radius=0.08, stroke_width=3)
        self.play(Create(glow), run_time=rt(0.42))
        pause(0.18)
        self.play(FadeOut(glow), run_time=rt(0.28))
    pause(3.2)

    dots = VGroup(
        *[
            Dot(
                [random.uniform(-7.2, 7.2), random.uniform(-3.7, 3.7), 0],
                radius=random.uniform(0.008, 0.02),
                color=interpolate_color(BLUE, CYAN, random.random()),
            ).set_opacity(0.35)
            for _ in range(190)
        ]
    )
    dots.set_z_index(-5)
    counter_card = self.soft_box(6.0, 2.25, color=CYAN, fill_opacity=0.055, stroke_opacity=0.65)
    counter = DecimalNumber(0, num_decimal_places=0, group_with_commas=True, font_size=38, color=TEXT)
    counter.set_font(FONT_CODE)
    counter_text = Text("comparisons analyzed", font=FONT_BODY, font_size=24, color=MUTED, disable_ligatures=True)
    counter_group = VGroup(counter, counter_text).arrange(DOWN, buff=0.18).move_to(counter_card)
    counter_shell = VGroup(counter_card, counter_group).move_to(RIGHT * 2.55 + UP * 0.35)
    counter_anchor = counter.get_center()
    counter.add_updater(lambda m: m.move_to(counter_anchor))
    self.play(
        FadeOut(math_caption),
        pipeline.animate.scale(0.72).to_edge(DOWN, buff=0.48).shift(RIGHT * 1.0),
        eye.animate.scale(0.86).to_edge(LEFT, buff=0.48).shift(UP * 1.08),
        FadeIn(dots),
        FadeIn(counter_shell, shift=LEFT * 0.15),
        run_time=rt(0.8),
    )
    self.play(ChangeDecimalToValue(counter, 1_000_000), run_time=rt(0.5))
    self.play(ChangeDecimalToValue(counter, 1_000_000_000), run_time=rt(0.5))
    self.play(ChangeDecimalToValue(counter, 200_000_000_000), run_time=rt(0.9))
    counter.clear_updaters()
    analyzed = Text("around 200 billion comparisons analyzed", font=FONT_BODY, font_size=25, color=YELLOW, disable_ligatures=True)
    analyzed.next_to(counter_shell, DOWN, buff=0.34)
    self.play(Write(analyzed), run_time=rt(0.65))
    pause(5.2)

    question_box = self.soft_box(10.9, 1.1, color=YELLOW, fill_opacity=0.055, stroke_opacity=0.72)
    question = Text("How can a tiny region inside your eye become an identity key?", font=FONT_TITLE, font_size=32, color=TEXT, weight=BOLD, disable_ligatures=True)
    self.fit_to_box(question, 10.1, 0.48).move_to(question_box)
    final_question = VGroup(question_box, question).to_edge(DOWN, buff=0.42)
    self.play(
        FadeOut(analyzed),
        FadeOut(pipeline),
        counter_shell.animate.scale(0.84).to_edge(RIGHT, buff=0.65).shift(UP * 0.15),
        eye.animate.scale(1.08).to_edge(LEFT, buff=0.82).shift(UP * 0.05),
        FadeIn(final_question, shift=UP * 0.12),
        run_time=rt(0.85),
    )
    pause(1.1)
    next_path = Text("eye image  ->  binary code  ->  decision", font=FONT_CODE, font_size=26, color=MUTED, disable_ligatures=True)
    self.fit_to_box(next_path, 8.6, 0.34)
    same_box = self.soft_box(2.25, 0.48, color=GREEN, fill_opacity=0.08, stroke_opacity=0.8)
    same_text = Text("Same person", font=FONT_TITLE, font_size=21, color=GREEN, weight=BOLD, disable_ligatures=True)
    self.fit_to_box(same_text, 1.92, 0.25).move_to(same_box)
    not_box = self.soft_box(1.6, 0.48, color=RED, fill_opacity=0.08, stroke_opacity=0.8)
    not_text = Text("or not", font=FONT_TITLE, font_size=21, color=RED, weight=BOLD, disable_ligatures=True)
    self.fit_to_box(not_text, 1.24, 0.25).move_to(not_box)
    decision_chips = VGroup(VGroup(same_box, same_text), VGroup(not_box, not_text)).arrange(RIGHT, buff=0.22)
    decision_chips.next_to(final_question, UP, buff=0.22)
    next_path.next_to(decision_chips, UP, buff=0.22)
    translation_box = self.soft_box(10.35, 0.68, color=CYAN, fill_opacity=0.055, stroke_opacity=0.68)
    translation = Text("biology  ->  geometry  ->  signal  ->  bits  ->  probability", font=FONT_CODE, font_size=23, color=TEXT, disable_ligatures=True)
    self.fit_to_box(translation, 9.65, 0.3).move_to(translation_box)
    translation_chain = VGroup(translation_box, translation).next_to(next_path, UP, buff=0.25)
    self.play(Write(next_path), run_time=rt(0.65))
    pause(0.8)
    self.play(FadeIn(decision_chips, shift=UP * 0.08), run_time=rt(0.55))
    pause(0.75)
    self.play(FadeIn(translation_chain, shift=UP * 0.08), run_time=rt(0.75))
    pause(1.2)
    self.hold_section()
    self.clear_scene()


class IrisPart0Hook(IrisBaseScene):
    """0:00-1:00 - The hook."""

    def construct(self):
        self.prepare_scene()
        self.add_section_voiceover("s00_hook")
        self.render_section(lambda: play_part_1(self), self.section_duration("s00_hook", 60))
