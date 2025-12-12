import os
import sys
import unittest

#allow import from parent
current_dir = os.path.dirname(__file__)
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

from filters import filter_graph, get_top_k_neighbors

class TestFilters(unittest.TestCase):
    def setUp(self):
        #sample graph for testing
        self.graph = {
            "bread": {"milk": 5, "eggs": 1},
            "milk": {"bread": 5, "butter": 3},
            "eggs": {"bread": 1},
            "butter": {"milk": 3}
        }


    #test filtering by min_weight only
    def test_min_weight(self):
        filtered = filter_graph(self.graph, min_weight=3)

        #bread-milk remains because weight=5
        self.assertIn("bread", filtered)
        self.assertIn("milk", filtered)
        self.assertEqual(filtered["bread"]["milk"], 5)
        #eggs removed because weight=1
        self.assertNotIn("eggs", filtered)

    #test filtering by focus_item
    def test_focus_item(self):
        filtered = filter_graph(self.graph, min_weight=1, focus_item="bread")

        #focus node must remain
        self.assertIn("bread", filtered)
        #neighbors of bread included
        self.assertIn("milk", filtered)
        self.assertIn("eggs", filtered)
        #only bread's immediate neighborhood
        self.assertEqual(len(filtered), 3)

    #test missing focus_item gives empty graph
    def test_missing_focus_item(self):
        filtered = filter_graph(self.graph, focus_item="xyz")
        self.assertEqual(filtered, {})

    #test empty graph gives empty output
    def test_empty_graph(self):
        filtered = filter_graph({}, min_weight=3)
        self.assertEqual(filtered, {})

    def test_top_k_basic(self):
        result = get_top_k_neighbors(self.graph, "milk", 2)
        expected = [
            ("bread", 5),
            ("butter", 3)
        ]
        self.assertEqual(result, expected)

    def test_top_k_less_than_k(self):
        result = get_top_k_neighbors(self.graph, "bread", 5)
        expected = [
            ("milk", 5),
            ("eggs", 1)
        ]
        self.assertEqual(result, expected)

    def test_top_k_k_equals_one(self):
        result = get_top_k_neighbors(self.graph, "milk", 1)
        self.assertEqual(result, [("bread", 5)])

    def test_top_k_item_not_in_graph(self):
        result = get_top_k_neighbors(self.graph, "cheese", 3)
        self.assertEqual(result, [])

    def test_top_k_invalid_k(self):
        result = get_top_k_neighbors(self.graph, "milk", 0)
        self.assertEqual(result, [])

if __name__ == "__main__":
    unittest.main()
