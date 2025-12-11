import matplotlib.pyplot as plt

#prepare top associated items for plotting
def prep_item_associations(graph, item, n):
    #item missing
    if item not in graph:
        return []
    neighbors = graph[item]
    #no neighbors
    if not neighbors:
        return []

    #convert mapping to list of tuples
    pairs = [(name, neighbors[name]) for name in neighbors]
    #sort by weight descending
    pairs.sort(key=lambda x: x[1], reverse=True)
    #limit to n
    return pairs[:n]

#horizontal bar chart using matplotlib
def plot_item_associations(graph, item, n=5):
    #prepare data
    data = prep_item_associations(graph, item, n)

    #no data to show
    if not data:
        print("no associations found or item missing")
        return

    names = [x[0] for x in data]
    weights = [x[1] for x in data]

    #plot horizontal bars
    plt.figure(figsize=(8, 5))
    bars = plt.barh(names, weights, color="skyblue")

    #highlight strongest association
    bars[0].set_color("orange")

    #add labels for each bar
    for bar, weight in zip(bars, weights):
        plt.text(
            bar.get_width() + 0.1,
            bar.get_y() + bar.get_height() / 2,
            str(weight),
            va="center"
        )

    #set title and labels
    plt.title(f"top co-purchased items with {item}")
    plt.xlabel("co-occurrence count")
    plt.ylabel("items")
    #largest on top
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()
