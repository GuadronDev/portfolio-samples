import json
import tempfile
import unittest
from pathlib import Path
from render import FPS, W, H, ease, frame_image, load_scenes, locate


class RenderTests(unittest.TestCase):
    def setUp(self):
        self.scenes = load_scenes(Path(__file__).with_name('scenes.json'))

    def test_start(self):
        self.assertEqual(locate(self.scenes, 0), (0, 0))

    def test_transition(self):
        self.assertEqual(locate(self.scenes, 3 * FPS), (1, 0))

    def test_end(self):
        with self.assertRaises(IndexError):
            locate(self.scenes, 9 * FPS)

    def test_negative(self):
        with self.assertRaises(IndexError):
            locate(self.scenes, -1)

    def test_easing(self):
        self.assertEqual([ease(-1), ease(0.5), ease(2)], [0, 0.5, 1])

    def test_frame_shape(self):
        frame = frame_image(self.scenes, 3 * FPS)
        self.assertEqual((frame.size, frame.mode), ((W, H), 'RGB'))

    def test_distinct_frames(self):
        self.assertNotEqual(frame_image(self.scenes, 0).tobytes(), frame_image(self.scenes, 35).tobytes())

    def test_invalid_manifest(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'bad.json'
            path.write_text(json.dumps([dict(self.scenes[0], seconds=0)]), encoding='utf-8')
            with self.assertRaises(ValueError):
                load_scenes(path)


if __name__ == '__main__':
    unittest.main()
