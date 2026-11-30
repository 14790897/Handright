# coding: utf-8
import random

import PIL.Image

from handright import Template, handwrite
from tests.util import get_default_font

SEED = "Handright"
TEXT = "我能吞下玻璃而不伤身体。" * 2


def get_strikethrough_template():
    return Template(
        background=PIL.Image.new(mode="L", size=(64, 64), color="white"),
        left_margin=3,
        top_margin=6,
        right_margin=3,
        bottom_margin=6,
        line_spacing=4,
        font=get_default_font(4),
        font_size_sigma=0,
        strikethrough_probability=1,
    )


def render(seed):
    images = handwrite(TEXT, get_strikethrough_template(), seed=seed)
    return [image.tobytes() for image in images]


def test_same_seed_ignores_global_random_state():
    random.seed(0)
    first = render(SEED)
    random.seed(12345)
    second = render(SEED)
    assert first == second


def test_seeded_handwrite_does_not_touch_global_random_state():
    random.seed(42)
    state = random.getstate()
    render(SEED)
    assert random.getstate() == state


def test_different_seeds_produce_different_output():
    assert render("Handright") != render("handright")


def test_output_stays_random_without_seed():
    assert render(None) != render(None)
