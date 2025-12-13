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
    #missing item
    if item not in graph:
        return []
    
    #queue holds (node, level)
    queue = [(item, 0)]
    visited = set([item])
    result = []

    while queue:
        current, level = queue.pop(0)

        #stop expanding when limit reached
        if level == depth:
            continue
        #explore neighbors
        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                result.append(neighbor)
                queue.append((neighbor, level + 1))

    return result


#recommend items for a basket
def recommend_for_basket(graph, basket, n):
    scores = {}
    #remove duplicates from basket
    basket = list(set(basket))

    #compute score for each candidate item
    for item in basket:
        if item not in graph:
            continue

        for neighbor, weight in graph[item].items():
            #do not recommend items already in basket
            if neighbor in basket:
                continue
            scores[neighbor] = scores.get(neighbor, 0) + weight

    #convert to list of tuples
    result = [(item, scores[item]) for item in scores]
    #sort descending by score
    result.sort(key=lambda x: x[1], reverse=True)
    return result[:n]

#get basic graph statistics
def get_graph_stats(graph):
    #empty graph
    if not graph:
        return {
            "num_nodes": 0,
            "num_edges": 0,
            "strongest_edge": None
        }

    #count nodes
    num_nodes = len(graph)
    seen = set()
    num_edges = 0
    strongest_edge = None
    max_weight = -1

    for item in graph:
        for neighbor, weight in graph[item].items():
            #to avoid double counting undirected edges
            key = tuple(sorted([item, neighbor]))
            if key in seen:
                continue
            seen.add(key)
            num_edges += 1

            #track strongest edge
            if weight > max_weight:
                max_weight = weight
                strongest_edge = (item, neighbor, weight)

    return {
        "num_nodes": num_nodes,
        "num_edges": num_edges,
        "strongest_edge": strongest_edge
    }

#get item popularity by total cooccurrence weight
def get_item_popularity(graph, k):
    #invalid k
    if k <= 0:
        return []
    popularity = {}

    #accumulate total weights per item
    for item in graph:
        total = 0
        for neighbor, weight in graph[item].items():
            total += weight
        #ignore isolated items
        if total > 0:
            popularity[item] = total

    #convert to list of tuples
    result = []
    for item, total in popularity.items():
        result.append((item, total))

    #sort by total weight descending
    result.sort(key=lambda x: x[1], reverse=True)

    #return top k
    return result[:k]
