import os
import unittest

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import pygame

from components.font_manager import get_font
from components.question_screen import _draw_wrapped_text_with_overlines


class ProbabilityTextLayoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pygame.init()
        pygame.display.set_mode((1, 1))

    @classmethod
    def tearDownClass(cls):
        pygame.quit()

    def test_wrapped_prompt_is_centered_and_fits_its_plate(self):
        surface = pygame.Surface((520, 180), pygame.SRCALPHA)
        plate = pygame.Rect(60, 40, 400, 68)
        text_area = plate.inflate(-24, -12)
        text = (
            "A fair six-sided die is rolled. Select the even outcomes, "
            "then give their probability as a simplified fraction."
        )

        _draw_wrapped_text_with_overlines(
            surface,
            text,
            text_area.x,
            text_area.y,
            get_font(20),
            (255, 255, 255),
            text_area.width,
            centered=True,
            max_height=text_area.height,
        )

        text_bounds = surface.get_bounding_rect()
        self.assertTrue(plate.contains(text_bounds))
        self.assertLessEqual(abs(text_bounds.centerx - plate.centerx), 2)


if __name__ == "__main__":
    unittest.main()
