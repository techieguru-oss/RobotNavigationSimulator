# Smart Robot Navigation Simulator

A visual pathfinding simulator built using Python and Pygame that demonstrates the A* (A-Star) search algorithm for intelligent robot navigation in a grid-based environment.

---

## Features

- Interactive grid environment
- Place Start and Goal nodes
- Draw obstacles manually
- A* Pathfinding Algorithm
- Real-time path visualization
- Open and Closed node exploration
- Path reconstruction
- Performance statistics
  - Nodes Explored
  - Path Length
  - Execution Time
- Modern dashboard UI

---

## Technologies Used

- Python
- Pygame
- Object-Oriented Programming (OOP)
- A* Search Algorithm

---

## Screenshots

### Dashboard

![Dashboard](assets/dashboard.png)

### Maze Setup

![Maze](assets/maze.png)

### Path Found

![Solution](assets/solution.png)

---

##  How to Run

### Clone Repository

```bash
git clone <repository-url>
cd RobotNavigationSimulator
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python main.py
```

---

## Controls

| Key | Action |
|------|---------|
| S | Place Start Node |
| E | Place Goal Node |
| O | Obstacle Mode |
| SPACE | Run A* Algorithm |
| R | Reset Grid |
| Left Click | Draw / Place Node |
| Right Click | Remove Cell |

---

## Algorithm Used

The simulator uses the A* Search Algorithm.

### Heuristic Function

Manhattan Distance:

h(n) = |x₁ − x₂| + |y₁ − y₂|

A* selects nodes using:

f(n) = g(n) + h(n)

where:

- g(n) = Actual cost from start node
- h(n) = Estimated cost to goal
- f(n) = Total evaluation cost

---

## Project Structure


RobotNavigationSimulator/
│
├── main.py
├── astar.py
├── grid.py
├── constants.py
├── ui.py
├── requirements.txt
├── README.md
│
└── assets/
    ├── dashboard.png
    ├── maze.png
    └── solution.png


---

##  Author

Akansha Singh

Computer Science Student

---

## Future Improvements

- Animated robot movement
- Clickable dashboard buttons
- Random maze generation
- Multiple pathfinding algorithms
  - Dijkstra
  - BFS
  - DFS
- Save and load environments