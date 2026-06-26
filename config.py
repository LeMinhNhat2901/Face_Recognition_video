from pathlib import Path

from manim import ManimColor


PROJECT_ROOT = Path(__file__).resolve().parent

ASSETS_DIR = PROJECT_ROOT / "assets"
MEDIA_DIR = PROJECT_ROOT / "media"
TTS_DIR = PROJECT_ROOT / "tts"

VIDEO_NAME = "iris_recognition_pipeline"

FRAME_WIDTH = 16
FRAME_HEIGHT = 9
FRAME_RATE = 30

BACKGROUND = ManimColor("#080A0F")
TEXT = ManimColor("#F4F7FB")
MUTED = ManimColor("#97A0B5")
CYAN = ManimColor("#39D5FF")
BLUE = ManimColor("#5B8CFF")
PURPLE = ManimColor("#A76DFF")
RED = ManimColor("#FF3B4F")
GREEN = ManimColor("#48D597")
YELLOW = ManimColor("#F8D36B")

FONT_TITLE = "Inter"
FONT_BODY = "Inter"
FONT_CODE = "Cascadia Mono"
