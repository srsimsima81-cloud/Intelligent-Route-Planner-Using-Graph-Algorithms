# 🚀 Intelligent Route Planner Using Graph Algorithms

## 📌 Overview

Intelligent Route Planner Using Graph Algorithms is a Data Structures and Algorithms project that computes the optimal route between locations using graph-based shortest path techniques. The system models locations as nodes and roads as weighted edges, then applies Dijkstra's Algorithm to determine the most efficient route. The project also demonstrates BFS and DFS graph traversal techniques and provides an interactive Streamlit-based user interface with route visualization.

## 🎯 Problem Statement

Modern navigation systems must determine efficient routes between locations while minimizing travel distance, cost, or time. This project simulates a route planning system by representing a city as a weighted graph and using graph algorithms to identify the shortest path between a selected source and destination.

## 🏭 Industry Relevance

Route optimization is widely used in:

* Google Maps
* Uber
* Ola
* Swiggy
* Zomato
* Amazon Logistics
* DHL
* FedEx
* Transportation Networks
* Smart City Infrastructure

These systems rely on graph algorithms, shortest path computation, route optimization, and traversal techniques to improve efficiency and reduce operational costs.

## 🧠 DSA Concepts Demonstrated

* Graph Data Structure
* Weighted Graphs
* Adjacency List Representation
* Breadth First Search (BFS)
* Depth First Search (DFS)
* Dijkstra's Algorithm
* Priority Queue
* Min Heap
* Shortest Path Computation
* Route Reconstruction

## ⚙️ System Workflow

User Selects Source and Destination → Graph Creation → Adjacency List Construction → BFS/DFS Traversal → Dijkstra Shortest Path Computation → Route Reconstruction → Distance Calculation → Route Visualization → Route Summary

## 🏗️ Architecture

User Input
↓
Source & Destination Selection
↓
Graph Construction
↓
Adjacency List Representation
↓
BFS / DFS Traversal
↓
Dijkstra Algorithm
↓
Shortest Path Reconstruction
↓
Distance Calculation
↓
Visualization
↓
Route Summary

## 🛠️ Tech Stack

### Frontend

* Streamlit

### Backend Logic

* Python

### Data Structures

* Graph
* Adjacency List
* Priority Queue
* Min Heap

### Visualization

* NetworkX
* Matplotlib

## 📂 Project Structure

```text
Intelligent-Route-Planner-Using-Graph-Algorithms/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   └── city_graph.json
│
├── outputs/
│   └── sample_output.txt
│
├── reports/
│   └── route_summary_report.md
│
├── images/
│
├── docs/
│   ├── architecture.md
│   ├── algorithm_explanation.md
│   └── future_enhancements.md
│
└── src/
    └── graph_algorithms.py
```

## 🔍 Algorithms Used

### Breadth First Search (BFS)

BFS explores graph nodes level by level and is commonly used for graph traversal and connectivity analysis.

Time Complexity: O(V + E)

### Depth First Search (DFS)

DFS explores nodes deeply before backtracking and is useful for graph traversal and path exploration.

Time Complexity: O(V + E)

### Dijkstra's Algorithm

Dijkstra's Algorithm computes the shortest path between nodes in a weighted graph with non-negative edge weights.

Time Complexity: O((V + E) log V)

## ▶️ Installation

Clone the repository:

git clone https://github.com/your-username/Intelligent-Route-Planner-Using-Graph-Algorithms.git

Move into the project directory:

cd Intelligent-Route-Planner-Using-Graph-Algorithms

Create a virtual environment:

python -m venv venv

Activate the environment:

Windows:

venv\Scripts\activate

Linux / Mac:

source venv/bin/activate

Install dependencies:

pip install -r requirements.txt

## ▶️ Run the Project

Start the Streamlit application:

streamlit run app.py

The application will launch in your browser at:

http://localhost:8501

## 📊 Sample Dataset

Locations:

A, B, C, D, E, F

Road Connections:

A ↔ B = 4
A ↔ C = 2
B ↔ D = 5
C ↔ D = 8
C ↔ E = 10
D ↔ E = 2
D ↔ F = 6
E ↔ F = 3

## 📈 Sample Output

Source: A

Destination: F

Optimal Route:

A → B → D → E → F

Total Distance:

14 km

BFS Traversal:

A → B → C → D → E → F

DFS Traversal:

A → B → D → C → E → F

Algorithm Used:

Dijkstra's Algorithm

## 📸 Screenshots

### Homepage

images/homepage.png

### Route Result

images/shortest_route.png

### BFS and DFS Traversal

images/bfs_dfs.png

### Graph Visualization

images/graph_visualization.png

## 📚 Learning Outcomes

Through this project, the following concepts were implemented and understood:

* Graph Modeling
* Weighted Graphs
* Graph Traversal Techniques
* BFS Implementation
* DFS Implementation
* Dijkstra Shortest Path Algorithm
* Priority Queue Operations
* Min Heap Optimization
* Route Optimization
* Data Visualization
* Streamlit Application Development
* Software Engineering Project Structure
* Git and GitHub Workflow

## 🚀 Future Enhancements

* Real City Map Integration
* OpenStreetMap Support
* Live Traffic Data
* A* Search Algorithm
* Toll Optimization
* Fuel Cost Optimization
* Eco-Friendly Routing
* Multiple Route Suggestions
* GPS Integration
* Real-Time Navigation

