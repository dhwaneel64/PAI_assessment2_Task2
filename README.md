# Supermarket Basket Analysis – Task 2


## Overview


This project implements a supermarket basket analysis system developed for Programming for AI – Assessment 2 (Task 2). The objective is to analyse co-purchase relationships between products using appropriate data structures and algorithms, with emphasis on justification, evaluation, and scalability rather than user interface design.


Transaction data is converted into a weighted co-purchase graph, which supports analytical queries such as frequent item associations, recommendations, graph traversal, and filtered visualisation.




## Key Features
-	Storage of transaction baskets in a relational (SQLite) database
-	Construction of a weighted, undirected co-purchase graph
-	Identification of frequent co-purchased item pairs
-	Item recommendations based on one or more basket items
-	Graph traversal (BFS) to explore related items within a given depth
-	Filtering using minimum co-occurrence thresholds and top-k selection
-	Focused visualisation of item relationships
-	Incremental graph updates when new transactions are added

  
## Data Structure and Algorithms  


Data structure:
Weighted undirected graph implemented using a dictionary of dictionaries


Algorithms:
- Pairwise aggregation for graph construction
- Sorting-based ranking for frequent item pairs and popularity
- Breadth-first search (BFS) for related item exploration
- Aggregation and ranking for basket-based recommendations

All analytical operations are performed on the same shared graph representation.



How to Run
1. Ensure Python 3 is installed
2. Install required dependency: pip install matplotlib
3. Run the file once import_csv_to_db.py 
4. Run the application using:
```bash
python main.py
```


The application launches a command-line menu to load data, build the graph, run analytical queries, and visualise item relationships.

Running Tests:
The project follows a test-driven development approach.


Run all tests using:
```bash
python -m unittest discover
```

## Notes

- The user interface is intentionally minimal and CLI-based
- Visualisation is limited to filtered subgraphs to maintain clarity and interpretability.
- The solution prioritises transparency, incremental updates, and analytical clarity over complex optimisation techniques.


## Author

Dhwaneel Patel

Student ID: 5757171

MSc Applied Artificial Intelligence

University of Warwick
