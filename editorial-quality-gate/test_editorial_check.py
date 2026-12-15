import unittest
from editorial_check import validate


class EditorialCheckTests(unittest.TestCase):
    def test_complete(self):
        items = [{'piece': 'a', 'format': f, 'reviewed': True}
                 for f in ('square', 'portrait')]
        self.assertEqual(validate(items, {'square', 'portrait'}), [])

    def test_missing_and_review(self):
        items = [{'piece': 'a', 'format': 'square', 'reviewed': False}]
        self.assertEqual(validate(items, {'square', 'portrait'}),
                         ['a/portrait: missing', 'a/square: review required'])

    def test_duplicate(self):
        item = {'piece': 'a', 'format': 'square', 'reviewed': True}
        self.assertEqual(validate([item, item], {'square'}),
                         ['a/square: duplicate'])

    def test_invalid_fields(self):
        self.assertEqual(validate([{'piece': 'a', 'format': []}], {'square'}),
                         ['No valid pieces', 'a: unexpected format'])

    def test_empty_batch(self):
        self.assertEqual(validate([], {'square'}), ['No valid pieces'])

    def test_no_formats(self):
        with self.assertRaises(ValueError):
            validate([], set())


if __name__ == '__main__':
    unittest.main()
