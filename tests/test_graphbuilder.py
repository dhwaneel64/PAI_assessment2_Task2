import os
import sys
import unittest

#to import graphbuilder.py from parent folder
current_dir = os.path.dirname(__file__)
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

from graphbuilder import (
    build_graph,
    update_graph_with_basket,
    get_neighbors
)

class TestGraphBuilder(unittest.TestCase):
    #test building graph from simple transactions
    def test_build_graph_basic(self):
        transactions = [
            ["bread", "milk"],
            ["bread", "eggs"],
            ["milk", "eggs"]
        ]
        graph = build_graph(transactions)

        #check items exist
        self.assertIn("bread", graph)
        self.assertIn("milk", graph)
        self.assertIn("eggs", graph)

        #check counts
        self.assertEqual(graph["bread"]["milk"], 1)
        self.assertEqual(graph["bread"]["eggs"], 1)
        self.assertEqual(graph["milk"]["eggs"], 1)

    #test graph updates correctly with new basket
    def test_update_graph(self):
        graph = {
            "bread": {"milk": 2},
            "milk": {"bread": 2}
        }
        update_graph_with_basket(graph, ["bread", "eggs"])

        #new connection added
        self.assertEqual(graph["bread"]["eggs"], 1)
        self.assertEqual(graph["eggs"]["bread"], 1)

        #old connection preserved
        self.assertEqual(graph["bread"]["milk"], 2)

    #test duplicate items in basket do not inflate counts
    def test_duplicate_items(self):
        graph = {}
        update_graph_with_basket(graph, ["milk", "milk", "bread"])

        #milk appears twice but should count only once
        self.assertEqual(graph["milk"]["bread"], 1)
        self.assertEqual(graph["bread"]["milk"], 1)

    #test empty graph and empty basket
    def test_empty_inputs(self):
        graph = build_graph([])
        self.assertEqual(graph, {})

        graph2 = {}
        update_graph_with_basket(graph2, [])
        self.assertEqual(graph2, {})

    #test get_neighbors
    def test_get_neighbors(self):
        graph = {
            "a": {"b": 3, "c": 1},
            "b": {"a": 3},
            "c": {"a": 1}
        }
        neighbors = get_neighbors(graph, "a")
        self.assertEqual(neighbors, {"b": 3, "c": 1})
        #missing item
        self.assertEqual(get_neighbors(graph, "x"), {})

if __name__ == "__main__":
    unittest.main()
