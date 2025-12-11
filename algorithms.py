#get top item pairs
def get_top_pairs(graph, n):
    pairs = []
    seen = set()
    #loop through all edges
    for item1 in graph:
        for item2 in graph[item1]:

            #unordered key to avoid duplicates
            key = tuple(sorted([item1, item2]))
            if key in seen:
                continue
            seen.add(key)

            #store pair with count
            count = graph[item1][item2]
            pairs.append((item1, item2, count))

    #sort by count descending
    pairs.sort(key=lambda x: x[2], reverse=True)
    return pairs[:n]

#get items associated with one item
def get_associated_items(graph, item, k):
    #missing item
    if item not in graph:
        return []
    neighbors = graph[item]

    #convert mapping to list of tuples
    result = [(n, neighbors[n]) for n in neighbors]

    #sort by count descending
    result.sort(key=lambda x: x[1], reverse=True)
    return result[:k]

#bfs to find related items
def bfs_related_items(graph, item, depth):
    pass

#recommend items for a basket
def recommend_for_basket(graph, basket, n):
    pass
