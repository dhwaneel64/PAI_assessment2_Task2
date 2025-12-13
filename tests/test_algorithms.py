import os
import sys
import unittest

#to import algorithms.py from parent folder
current_dir = os.path.dirname(__file__)
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

from algorithms import (
    get_top_pairs,
    get_associated_items,
    bfs_related_items,
    recommend_for_basket,
    get_graph_stats,
    get_item_popularity
)

class TestAlgorithms(unittest.TestCase):
    def setUp(self):
        #simple graph for testing
        self.graph = {
            "bread": {"milk": 3, "eggs": 1},
            "milk": {"bread": 3, "eggs": 2},
            "eggs": {"bread": 1, "milk": 2},
            "butter": {}
        }

    #test top n item pairs by frequency
    def test_get_top_pairs(self):
        result = get_top_pairs(self.graph, 2)
        #highest two pairs: (bread,milk)=3 and (milk,eggs)=2
        self.assertEqual(result[0], ("bread", "milk", 3))
        self.assertEqual(result[1], ("milk", "eggs", 2))

    #test associated items of a single item
    def test_get_associated_items(self):
        result = get_associated_items(self.graph, "bread", 2)
        #milk first (3), eggs second (1)
        self.assertEqual(result, [("milk", 3), ("eggs", 1)])

        #missing item returns empty list
        self.assertEqual(get_associated_items(self.graph, "xyz", 3), [])

    #test bfs traversal within depth
    def test_bfs_related_items(self):
        result = bfs_related_items(self.graph, "bread", 1)
        #depth 1: only direct neighbors
        self.assertCountEqual(result, ["milk", "eggs"])

        #depth 2 (still only milk and eggs in this case)
        result2 = bfs_related_items(self.graph, "bread", 2)
        self.assertCountEqual(result2, ["milk", "eggs"])

        #missing item
        self.assertEqual(bfs_related_items(self.graph, "xyz", 2), [])

    #test basket recommendation
    def test_recommend_for_basket(self):
        basket = ["bread"]
        result = recommend_for_basket(self.graph, basket, 2)

        #milk more associated than eggs
        self.assertEqual(result[0], ("milk", 3))
        self.assertEqual(result[1], ("eggs", 1))

        #recommendation with two items
        result2 = recommend_for_basket(self.graph, ["bread", "milk"], 1)
        #combined score for eggs = 1 + 2 = 3
        self.assertEqual(result2[0], ("eggs", 3))


    #test graph statistics
    def test_get_graph_stats(self):
        stats = get_graph_stats(self.graph)

        #number of nodes
        self.assertEqual(stats["num_nodes"], 4)

        #edges: bread-milk, bread-eggs, milk-eggs
        self.assertEqual(stats["num_edges"], 3)

        #strongest edge is bread-milk with weight 3
        self.assertEqual(stats["strongest_edge"], ("bread", "milk", 3))


    #test item popularity
    def test_global_item_popularity_basic(self):
        result = get_item_popularity(self.graph, 2)

        expected = [
            ("milk", 5),  
            ("bread", 4)  
        ]
        self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()
