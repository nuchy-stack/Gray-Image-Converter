import tempfile
import unittest
from pathlib import Path

from PIL import Image

from main import apply_grayscale, load_image, rotate_image


class ImageProcessorTests(unittest.TestCase):
    def test_load_image_from_path(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            image_path = Path(tmp_dir) / "sample.png"
            Image.new("RGB", (10, 10), (255, 0, 0)).save(image_path)

            loaded = load_image(str(image_path))

            self.assertEqual(loaded.size, (10, 10))
            self.assertEqual(loaded.mode, "RGB")

    def test_apply_grayscale(self):
        image = Image.new("RGB", (4, 2), (10, 20, 30))

        gray = apply_grayscale(image)

        self.assertEqual(gray.mode, "L")
        self.assertNotEqual(gray.getpixel((0, 0)), image.getpixel((0, 0)))

    def test_rotate_image(self):
        image = Image.new("RGB", (4, 2), (10, 20, 30))

        rotated = rotate_image(image, 90)

        self.assertEqual(rotated.size, (2, 4))


if __name__ == "__main__":
    unittest.main()