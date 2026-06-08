# 🚀 Intelligent Route Planner Using Graph Algorithms

<p align="center">
  <img src="images/architecture.png" alt="Project Banner" width="800"/>
</p>

<p align="center">
  <strong>A DSA-Based Route Optimization System Using Graph Algorithms</strong>
</p>

<p align="center">
  Graphs • BFS • DFS • Dijkstra • Priority Queue • NetworkX • Matplotlib • Python
</p>

---

# 📌 Project Overview

The **Intelligent Route Planner Using Graph Algorithms** is a Data Structures & Algorithms project that simulates how modern navigation and logistics systems determine optimized routes between locations.

The project models locations as **graph nodes** and roads as **weighted edges**, then applies **Dijkstra's Algorithm** to calculate the shortest path between a source and destination.

This project demonstrates real-world applications of Graph Theory and is inspired by systems used in:

* Google Maps
* Uber
* Ola
* Swiggy
* Zomato
* Amazon Logistics
* FedEx
* Transportation Networks

---

# 🎯 Problem Statement

Finding the most efficient route between two locations is a critical challenge in navigation, transportation, and logistics.

Without route optimization:

* Increased travel time
* Higher fuel consumption
* Delayed deliveries
* Increased operational costs

This project solves the problem by:

* Representing locations as graph nodes
* Representing roads as weighted edges
* Computing shortest paths
* Generating route reports
* Visualizing routes and network structures

---

# ✨ Features

### Core Features

✅ Graph Representation using Adjacency Lists

✅ Breadth First Search (BFS)

✅ Depth First Search (DFS)

✅ Dijkstra’s Shortest Path Algorithm

✅ Priority Queue (Min Heap)

✅ Route Reconstruction

✅ Distance Calculation

✅ Travel Time Estimation

✅ Route Summary Generation

---

### Advanced Features

✅ Graph Visualization

✅ PNG Graph Export

✅ JSON Dataset Integration

✅ CSV Location Dataset

✅ Graph Analytics Dashboard

✅ Unit Testing

✅ GitHub Actions CI/CD

✅ Professional Documentation

---

# 🏗 System Architecture

```text
User Input
      │
      ▼
Source & Destination
      │
      ▼
Graph Construction
      │
      ▼
Adjacency List
      │
 ┌────┴────┐
 ▼         ▼
BFS       DFS
 │         │
 └────┬────┘
      ▼
Dijkstra Algorithm
      │
      ▼
Shortest Path
      │
      ▼
Route Reconstruction
      │
      ▼
Route Summary
      │
      ▼
Visualization
      │
      ▼
Output Files
```

---

# 🧠 DSA Concepts Used

| Concept              | Implementation            |
| -------------------- | ------------------------- |
| Graph                | Weighted Undirected Graph |
| Adjacency List       | Graph Storage             |
| BFS                  | Graph Traversal           |
| DFS                  | Graph Traversal           |
| Dijkstra             | Shortest Path             |
| Priority Queue       | Min Heap                  |
| Route Reconstruction | Parent Tracking           |
| Complexity Analysis  | Algorithm Evaluation      |

---

# 📂 Project Structure

```text
Intelligent-Route-Planner-Graph-Algorithms/

│
├── main.py
│
├── README.md
├── requirements.txt
├── LICENSE
├── .gitignore
│
├── data/
│   ├── city_graph.json
│   ├── sample_routes.json
│   └── locations.csv
│
├── src/
│   ├── graph.py
│   ├── bfs.py
│   ├── dfs.py
│   ├── dijkstra.py
│   ├── route_reconstruction.py
│   ├── route_summary.py
│   ├── file_handler.py
│   ├── utils.py
│   ├── graph_stats.py
│   └── visualization.py
│
├── outputs/
│
├── docs/
│   ├── Architecture.md
│   ├── Algorithm_Analysis.md
│   ├── Interview_Questions.md
│   └── Project_Report.md
│
├── tests/
│   ├── test_bfs.py
│   ├── test_dfs.py
│   └── test_dijkstra.py
│
└── .github/
    └── workflows/
        └── python.yml
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Intelligent-Route-Planner-Using-Graph-Algorithms.git

cd Intelligent-Route-Planner-Using-Graph-Algorithms
```

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Project

```bash
python main.py
```

---

# 🖥 Example Execution

### Input

```text
Source      : Home
Destination : Airport
```

### Output

```text
Optimized Route

Home -> Mall -> Hospital -> Office -> Airport

Distance : 14 km

Estimated Time : 21 minutes
```

---

# 📊 Graph Analytics Example

```text
GRAPH ANALYTICS

Total Locations : 6

Total Roads : 8
```

---

# 📈 Visualization

The project can generate a visual representation of the city graph.

### Generated Output

```text
outputs/graph_visualization.png
```

Add your screenshot below:

![Graph Visualization](images/graph_visualization.png)

---

# 🧪 Running Tests

Run all tests:

```bash
pytest
```

Expected Output:

```text
3 passed in 0.10s
```

---

# 🔄 GitHub Actions CI/CD

Every push automatically:

* Installs dependencies
* Executes tests
* Validates project integrity

Workflow File:

```text
.github/workflows/python.yml
```

---

# ⏱ Complexity Analysis

## BFS

Time Complexity:

```text
O(V + E)
```

Space Complexity:

```text
O(V)
```

---

## DFS

Time Complexity:

```text
O(V + E)
```

Space Complexity:

```text
O(V)
```

---

## Dijkstra

Time Complexity:

```text
O((V + E) log V)
```

Space Complexity:

```text
O(V)
```

---

# 🌍 Real World Applications

### Navigation Systems

* Google Maps
* Apple Maps

### Ride Sharing Platforms

* Uber
* Ola

### Food Delivery

* Swiggy
* Zomato

### Logistics & Transportation

* Amazon Logistics
* FedEx
* DHL

### Smart City Transportation

* Metro Systems
* Bus Route Optimization

---

# 📸 Screenshots

## Project Structure

Add Screenshot:

```text
images/project_structure.png
```

---

## BFS Traversal

```text
images/bfs_output.png
```

---

## DFS Traversal

```text
images/dfs_output.png
```

---

## Dijkstra Output

```text
images/dijkstra_output.png
```

---

## Route Summary

```text
images/route_summary.png
```

---

## Graph Visualization

```text
images/graph_visualization.png
```

---

# 🎤 Interview Questions

### Explain Your Project

I developed an Intelligent Route Planner using Graph Algorithms.

Locations are represented as graph nodes and roads are represented as weighted edges.

The project uses:

* Graph Data Structures
* BFS
* DFS
* Dijkstra Algorithm
* Priority Queue (Min Heap)

to calculate optimized routes between locations and generate route reports with graph visualizations.

---

### Why Dijkstra's Algorithm?

Dijkstra efficiently finds the shortest path in weighted graphs with non-negative edge weights.

---

### Why Adjacency Lists?

Adjacency Lists provide efficient memory usage and faster graph traversal operations.

---

# 📚 Learning Outcomes

Through this project I learned:

* Graph Theory
* BFS Traversal
* DFS Traversal
* Dijkstra Algorithm
* Priority Queues
* Route Optimization
* Network Visualization
* Software Project Structuring
* GitHub Workflows
* Unit Testing

---

# 🚀 Future Enhancements

* A* Search Algorithm
* Traffic Prediction
* Live Map Integration
* Flask Web Dashboard
* Multi-Destination Route Planning
* Delivery Fleet Optimization
* GPS Integration
* Real-Time ETA Calculation

---

# 👨‍💻 Author

**Deepak Kumar**

B.Tech Student | DSA Enthusiast | Software Developer

---

# ⭐ Support

If you found this project useful:

⭐ Star the repository

🍴 Fork the repository

🛠 Contribute improvements

📢 Share with fellow developers

---

## Built with ❤️ using Python, Graph Algorithms, and Data Structures
