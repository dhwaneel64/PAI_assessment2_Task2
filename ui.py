from dblayer import load_transactions, insert_basket
from graphbuilder import build_graph, update_graph_with_basket
from algorithms import (
    get_top_pairs,
    get_associated_items,
    bfs_related_items,
    recommend_for_basket,
    get_graph_stats,
    get_item_popularity
)
from filters import filter_graph
from visualization import plot_item_associations

#read integer with validation
def read_int(prompt, min_value=None):
    while True:
        text = input(prompt).strip()
        if text == "":
            print("please enter a value")
            continue
        try:
            value = int(text)
        except ValueError:
            print("invalid input, please enter a number")
            continue

        if min_value is not None and value < min_value:
            print(f"please enter a number >= {min_value}")
            continue

        return value

#read non-empty string
def read_text(prompt):
    while True:
        text = input(prompt).strip()
        if text == "":
            print("input cannot be empty")
            continue
        return text

#parse basket from comma separated string
def read_basket(prompt):
    while True:
        line = input(prompt).strip()
        if line == "":
            print("basket cannot be empty")
            continue

        parts = [p.strip() for p in line.split(",")]
        items = [p for p in parts if p != ""]

        if not items:
            print("please enter at least one item")
            continue

        return items

#ensure transactions are loaded
def ensure_transactions(transactions):
    if not transactions:
        print("no transactions loaded, choose option 1 first")
        return False
    return True

#ensure graph is built
def ensure_graph(graph):
    if not graph:
        print("graph not built yet, choose option 2 first")
        return False
    return True

def start(conn):
    transactions = []
    graph = {}

    while True:
        print()
        print("supermarket analysis system")
        print("---------------------------")
        print("1. load transactions from database")
        print("2. build graph from transactions")
        print("3. show top co-purchased item pairs")
        print("4. show associated items for a product")
        print("5. recommend items for a basket")
        print("6. visualize associations for a product")
        print("7. add new transaction basket")
        print("8. show graph statistics")
        print("9. show item popularity")
        print("10. explore related items within depth (bfs)")
        print("11. exit")

        choice = input("enter choice (1-10): ").strip()

        if choice == "1":
            transactions = load_transactions(conn)
            print(f"loaded {len(transactions)} transactions from database")

        elif choice == "2":
            if not ensure_transactions(transactions):
                continue

            graph = build_graph(transactions)

            node_count = len(graph)
            edge_count = 0
            for item in graph:
                edge_count += len(graph[item])
            edge_count //= 2

            print(f"graph built with {node_count} items and {edge_count} connections")

        elif choice == "3":
            if not ensure_graph(graph):
                continue

            n = read_int("enter number of pairs to show: ", min_value=1)

            pairs = get_top_pairs(graph, n)
            if not pairs:
                print("no pairs found")
                continue

            print("top co-purchased pairs:")
            for item1, item2, count in pairs:
                print(f"- {item1} + {item2}: {count}")

        elif choice == "4":
            if not ensure_graph(graph):
                continue

            item = read_text("enter item name: ")

            if item not in graph:
                print("item not found in graph")
                continue

            k = read_int("enter number of associated items to show: ", min_value=1)

            neighbors = get_associated_items(graph, item, k)
            if not neighbors:
                print("no associations found for this item")
                continue

            print(f"items frequently bought with {item}:")
            for name, count in neighbors:
                print(f"- {name}: {count}")

        elif choice == "5":
            if not ensure_graph(graph):
                continue

            basket = read_basket("enter basket items separated by commas: ")
            n = read_int("enter number of items to recommend: ", min_value=1)

            recommendations = recommend_for_basket(graph, basket, n)
            if not recommendations:
                print("no recommendations found for this basket")
                continue

            print("recommended items:")
            for name, score in recommendations:
                print(f"- {name}: score {score}")

        elif choice == "6":
            if not ensure_graph(graph):
                continue

            item = read_text("enter item name to visualize: ")

            if item not in graph:
                print("item not found in graph")
                continue

            min_support = read_int("enter minimum co-occurrence to include: ", min_value=1)
            top_n = read_int("enter maximum number of neighbors to show: ", min_value=1)

            filtered = filter_graph(graph, min_weight=min_support, focus_item=item)
            plot_item_associations(filtered, item, top_n)

        elif choice == "7":
            basket = read_basket("enter new basket items separated by commas: ")

            insert_basket(conn, basket)
            transactions.append(basket)

            if graph:
                update_graph_with_basket(graph, basket)

            print("basket added and stored in database")

        elif choice == "8":
            if not ensure_graph(graph):
                continue

            stats = get_graph_stats(graph)
            print("graph statistics:")
            print("items:", stats["num_nodes"])
            print("associations:", stats["num_edges"])
            print("strongest association:", stats["strongest_edge"])

        elif choice == "9":
            if not ensure_graph(graph):
                continue

            k = read_int("enter top k items: ", min_value=1)
            popularity = get_item_popularity(graph, k)

            if not popularity:
                print("no popularity data available")
                continue

            print("most popular items:")
            for item, score in popularity:
                print(f"- {item}: total weight {score}")
            
        elif choice == "10":
            #explore related items using bfs
            if not ensure_graph(graph):
                continue

            item = read_text("enter start item: ")

            if item not in graph:
                print("item not found in graph")
                continue

            depth = read_int("enter depth (>=1): ", min_value=1)

            related = bfs_related_items(graph, item, depth)

            if not related:
                print("no related items found")
                continue

            max_show = int(input("enter how many results to show: "))
            result = bfs_related_items(graph, item, depth)
            print(f"{max_show} items related to {item} within depth {depth}:")
            for i in result[:max_show]:
                print("-" ,i)

        elif choice == "11":
            print("exiting application")
            break

        else:
            print("invalid choice, please enter a number between 1 and 10")
