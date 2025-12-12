#filter graph by min_weight or focus_item
def filter_graph(graph, min_weight=1, focus_item=None):
    #empty graph
    if not graph:
        return {}

    #focus item provided but missing
    if focus_item is not None and focus_item not in graph:
        return {}

    #case 1: focus item specified
    if focus_item is not None:
        filtered = {}
        #add focus item node
        filtered[focus_item] = {}
        #loop neighbors of focus item
        for neighbor, weight in graph[focus_item].items():
            #skip weak edges
            if weight < min_weight:
                continue
            #add edge in both directions
            filtered[focus_item][neighbor] = weight
            if neighbor not in filtered:
                filtered[neighbor] = {}
            filtered[neighbor][focus_item] = weight

        return filtered

    #case 2: only min_weight filter
    filtered = {}
    for item in graph:
        for neighbor, weight in graph[item].items():
            #skip low weights
            if weight < min_weight:
                continue
            
            #ensure nodes exist
            if item not in filtered:
                filtered[item] = {}
            if neighbor not in filtered:
                filtered[neighbor] = {}

            #add edge
            filtered[item][neighbor] = weight
            filtered[neighbor][item] = weight

    return filtered

#get top k neighbors for an item
def get_top_k_neighbors(graph, item, k):
    #invalid k
    if k <= 0:
        return []
    
    #missing item
    if item not in graph:
        return []
    neighbors = graph[item]

    #convert to list of (item, weight)
    pairs = []
    for name in neighbors:
        pairs.append((name, neighbors[name]))
    #sort by weight descending
    pairs.sort(key=lambda x: x[1], reverse=True)

    #return top k
    return pairs[:k]
