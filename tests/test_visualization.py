import os
import sys
import unittest

#to import visualization.py from parent folder
current_dir = os.path.dirname(__file__)
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

from visualization import prep_item_associations

class TestVisualization(unittest.TestCase):

    def setUp(self):
        self.graph = {
            "bread": {"milk": 5, "eggs": 2, "butter": 8},
            "milk": {"bread": 5},
            "eggs": {"bread": 2},
            "butter": {"bread": 8}
        }

    #test sorting by descending weight
    def test_sorted_associations(self):
        result = prep_item_associations(self.graph, "bread", 3)
        self.assertEqual(result[0], ("butter", 8))
        self.assertEqual(result[1], ("milk", 5))
        self.assertEqual(result[2], ("eggs", 2))

    #test limiting to n items
    def test_limit(self):
        result = prep_item_associations(self.graph, "bread", 2)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0], ("butter", 8))
        self.assertEqual(result[1], ("milk", 5))

    #test missing item returns empty list
    def test_missing_item(self):
        result = prep_item_associations(self.graph, "xyz", 5)
        self.assertEqual(result, [])

    #test graph with no neighbors
    def test_no_neighbors(self):
        graph = {"solo": {}}
        result = prep_item_associations(graph, "solo", 3)
        self.assertEqual(result, [])

if __name__ == "__main__":
    unittest.main()
