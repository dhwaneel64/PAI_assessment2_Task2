#build full graph from transactions
def build_graph(transactions):
    graph = {}

    #each basket is a list of items
    for basket in transactions:
        update_graph_with_basket(graph, basket)
    return graph

#update graph with new basket
def update_graph_with_basket(graph, basket):
    #remove duplicates from basket
    unique_items = list(set(basket))
    n = len(unique_items)
    for i in range(n):
        item1 = unique_items[i]

        #ensure item1 exists
        if item1 not in graph:
            graph[item1] = {}

        for j in range(i + 1, n):
            item2 = unique_items[j]

            #ensure item2 exists
            if item2 not in graph:
                graph[item2] = {}

            #increment counts both ways
            graph[item1][item2] = graph[item1].get(item2, 0) + 1
            graph[item2][item1] = graph[item2].get(item1, 0) + 1

#return neighbors of an item
def get_neighbors(graph, item):
    if item not in graph:
        return {}
    return graph[item]
