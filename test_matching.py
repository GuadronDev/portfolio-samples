import unittest
from matching import Brief, Listing, shortlist

class MatchingTest(unittest.TestCase):
    def test_order_and_human_gate(self):
        ls = [Listing("p", "North", 180, 3, owned=False),
              Listing("b", "North", 210, 3),
              Listing("a", "North", 210, 3)]
        self.assertEqual(shortlist(Brief("north", 220, 3), ls),
                         {"status": "review_required", "listing_ids": ["a", "b", "p"]})

    def test_filters(self):
        ls = [Listing("location", "South", 180, 3),
              Listing("price", "North", 221, 3),
              Listing("beds", "North", 200, 2),
              Listing("unavailable", "North", 185, 3, available=False),
              Listing("ok", " North ", 220, 3)]
        self.assertEqual(shortlist(Brief("north", 220, 3), ls)["listing_ids"], ["ok"])

    def test_empty_inventory(self):
        self.assertEqual(shortlist(Brief("North", 100, 3), []),
                         {"status": "review_required", "listing_ids": []})

    def test_invalid_brief(self):
        for brief in (Brief("", 100, 3), Brief("North", 0, 3),
                      Brief("North", True, 3), Brief("North", 100, -1)):
            with self.subTest(brief=brief), self.assertRaises(ValueError):
                shortlist(brief, [])

if __name__ == "__main__":
    unittest.main()
