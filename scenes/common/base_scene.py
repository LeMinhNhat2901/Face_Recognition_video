from manim import *

from config import BACKGROUND, CYAN, FONT_BODY, FONT_TITLE, MUTED, TEXT


class ProjectScene(Scene):
    """Small house style layer for the project scenes."""

    def setup(self):
        self.camera.background_color = BACKGROUND

    def soft_box(self, width: float, height: float, color=CYAN, fill_opacity: float = 0.045, stroke_opacity: float = 0.55):
        return RoundedRectangle(
            width=width,
            height=height,
            corner_radius=0.08,
            color=color,
            stroke_width=1.6,
            stroke_opacity=stroke_opacity,
            fill_color=color,
            fill_opacity=fill_opacity,
        )

    def fit_to_box(self, mob: Mobject, max_width: float, max_height: float) -> Mobject:
        if mob.width > max_width:
            mob.scale_to_fit_width(max_width)
        if mob.height > max_height:
            mob.scale_to_fit_height(max_height)
        return mob

    def title_card(self, title: str, subtitle: str | None = None, run_time: float = 0.8):
        title_mob = Text(title, font=FONT_TITLE, font_size=44, color=TEXT, weight=BOLD, disable_ligatures=True)
        group = VGroup(title_mob)
        if subtitle:
            subtitle_mob = Text(subtitle, font=FONT_BODY, font_size=22, color=MUTED, disable_ligatures=True)
            subtitle_mob.next_to(title_mob, DOWN, buff=0.25)
            group.add(subtitle_mob)
        group.move_to(ORIGIN)
        self.play(FadeIn(group, shift=UP * 0.2), run_time=run_time)
        self.wait(0.25)
        return group

    def corner_caption(self, text: str, color=TEXT):
        caption = Text(text, font=FONT_BODY, font_size=20, color=color, disable_ligatures=True)
        caption.to_corner(UL, buff=0.35)
        return caption

    def clear_scene(self, *keep):
        keep_set = set(keep)
        background = getattr(self, "_background_group", None)
        if background is not None:
            keep_set.add(background)
        removable = [mob for mob in self.mobjects if mob not in keep_set]
        if removable:
            self.play(*[FadeOut(mob) for mob in removable], run_time=0.45)
