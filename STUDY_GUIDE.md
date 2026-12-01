# Study Guide - Algorithm Summary Project

Course: Algorithms - Dr. Ayman Youssef Mahgoub

This guide is written for a four-person group presentation. Each part gives one
member the main explanation, a small trace to draw on the whiteboard, and five
likely professor questions with simple answers.

The program shows five algorithms:

- Bubble Sort
- Insertion Sort
- Merge Sort
- BFS (Breadth-First Search)
- DFS (Depth-First Search)

The source files are:

- `algorithms.py` - the five algorithms
- `main.py` - the Tkinter window, drawing, and animation
- `README.md` - how to run and use the app

---

# Part 1 - The Project and Bubble Sort

## 1.1 The idea in one minute

The project is a small teaching lab. The student can enter numbers and watch a
sorting algorithm work, or choose a small numbered graph and watch BFS or DFS
visit the nodes.

The app shows three things for every run:

1. The steps of the algorithm.
2. The operation counts, such as comparisons and moves.
3. The time taken in milliseconds.

The main lesson is that different algorithms solve different problems, and
even algorithms that solve the same problem can do different amounts of work.

## 1.2 Algorithm and Big-O

An **algorithm** is a clear, finite list of steps that solves a problem.

**Big-O** describes how the work grows when the input gets bigger. It does not
give an exact number of seconds. It describes the shape of the growth:

- O(1): constant work.
- O(n): work grows in a straight line with the input.
- O(n^2): work grows with the square of the input.
- O(n log n): better than O(n^2) for large inputs.
- O(V + E): work grows with the number of graph nodes and edges.

Small inputs can make any algorithm look fast. Big-O matters when the input
becomes large.

## 1.3 Bubble Sort

Bubble Sort compares neighbors:

1. Compare the first two values.
2. If the left value is bigger, swap them.
3. Move one place to the right and repeat.
4. After one full pass, the biggest value is at the end.
5. Repeat for the remaining values.

The app uses an early stop. If a whole pass makes no swaps, the list is already
sorted and the algorithm stops.

## 1.4 Bubble Sort trace

Input: `[5, 2, 9, 1, 7, 3]`

| Pass | Result after the pass |
| --- | --- |
| Start | 5, 2, 9, 1, 7, 3 |
| Pass 1 | 2, 5, 1, 7, 3, 9 |
| Pass 2 | 2, 1, 5, 3, 7, 9 |
| Pass 3 | 1, 2, 3, 5, 7, 9 |
| Pass 4 | No swaps, so stop |

The program reports 14 comparisons and 8 swaps for this input.

## 1.5 Complexity

- Time: O(n^2) average and worst.
- Best time: O(n) when the list is already sorted and early stop is used.
- Extra space: O(1), because the algorithm only needs a few variables.
- Stable: yes, equal values keep their relative order.

## 1.6 Five likely questions - Part 1

**1. What is an algorithm?**

A finite sequence of clear steps that takes an input and produces a correct
output.

**2. What does Big-O measure?**

An upper bound on how the running time or memory grows as the input size grows.
It ignores constant factors and small details.

**3. Why is Bubble Sort O(n^2)?**

There are about n passes. Each pass checks about n pairs. n times n gives n^2.

**4. Why can Bubble Sort have an O(n) best case?**

If the list is already sorted, the first pass makes no swaps. The early-stop
check ends the algorithm after that single pass.

**5. Is Bubble Sort used in real programs?**

It is mainly used for teaching because it is simple. For large lists, O(n log n)
algorithms such as Merge Sort are much faster.

---

# Part 2 - Insertion Sort and Merge Sort

## 2.1 Insertion Sort

Insertion Sort works like sorting playing cards in your hand:

1. Start with the first value as a sorted part.
2. Take the next value. It is called the key.
3. Compare the key with the values on its left.
4. Shift bigger values one place to the right.
5. Put the key in the empty place.
6. Repeat until the whole list is sorted.

The app shows the shifting and the final placement as separate steps.

## 2.2 Insertion Sort trace

Input: `[5, 2, 9]`

| Step | List |
| --- | --- |
| Start | 5, 2, 9 |
| Key 2: shift 5 right | 5, 5, 9 |
| Place key 2 | 2, 5, 9 |
| Key 9: compare with 5 | 2, 5, 9 |
| Place key 9 | 2, 5, 9 |

The duplicate 5 is temporary. It shows the empty place that the key will fill.

## 2.3 Complexity of Insertion Sort

- Best time: O(n) when the list is already sorted.
- Average and worst time: O(n^2).
- Extra space: O(1).
- Stable: yes.
- Good for small lists and nearly sorted lists.

## 2.4 Merge Sort

Merge Sort uses divide and conquer:

1. Split the list into two halves.
2. Recursively sort each half.
3. Merge the two sorted halves into one sorted list.

The merge step is the important part. Compare the front values of the two
sorted halves, take the smaller one, and continue until both halves are empty.

## 2.5 Merge Sort trace

Input: `[5, 2, 9, 1]`

```text
Split: [5, 2] and [9, 1]

Sort [5, 2]:
  Merge [5] and [2] -> [2, 5]

Sort [9, 1]:
  Merge [9] and [1] -> [1, 9]

Merge [2, 5] and [1, 9]:
  2 and 1 -> take 1
  2 and 9 -> take 2
  5 and 9 -> take 5
  only 9 left -> take 9
  result: [1, 2, 5, 9]
```

## 2.6 Complexity of Merge Sort

- Time: O(n log n) in the best, average, and worst cases.
- Extra space: O(n), because merging needs temporary arrays.
- Stable: yes if the merge takes from the left half when values are equal.
- The log n comes from repeatedly splitting the list in half.
- Each level of splitting does O(n) merge work.

## 2.7 Five likely questions - Part 2

**1. How is Insertion Sort like sorting cards?**

You keep a sorted hand. You pick the next card and insert it into the correct
place by shifting larger cards to the right.

**2. Why is Insertion Sort O(n) in the best case?**

If the list is already sorted, each key is compared once with the value on its
left and no shifting is needed. That is about n comparisons.

**3. Why is Merge Sort O(n log n)?**

The list is split in half about log n times. At each level, merging all the
pieces takes O(n) work. n times log n gives O(n log n).

**4. Is Merge Sort in-place?**

No. It uses temporary left and right lists during merging, so it needs O(n)
extra space. The app's merge function writes the merged values into a working
list.

**5. Why can Merge Sort be faster than Bubble Sort on large inputs?**

For large n, O(n log n) grows much more slowly than O(n^2). Merge Sort does more
setup and uses extra memory, but it avoids the huge number of comparisons that
Bubble Sort needs.

---

# Part 3 - Breadth-First Search (BFS)

## 3.1 Graph terms

A graph has **nodes** (also called vertices) and **edges** (roads between
nodes). In this project the nodes are numbers 1 to 7, and the edges are lines
between them.

The graphs are **unweighted** and **undirected**:

- Unweighted means every edge counts as one step.
- Undirected means an edge can be used in both directions.

## 3.2 The queue

BFS uses a **queue**, which is First-In-First-Out (FIFO).

1. Put the start node in the queue.
2. Take the node at the front with `popleft()`.
3. Add its unvisited neighbors to the back.
4. Repeat until the queue is empty.

The code uses `collections.deque`, because `popleft()` on a deque is O(1).
Removing the first item from a normal Python list is O(n).

## 3.3 BFS trace on Example 1

Start at node 1.

| Step | Pop | Add to queue | Queue after | Visit order |
| --- | --- | --- | --- | --- |
| 1 | 1 | 2, 3 | 2, 3 | 1 |
| 2 | 2 | 4, 5 | 3, 4, 5 | 1, 2 |
| 3 | 3 | 6, 7 | 4, 5, 6, 7 | 1, 2, 3 |
| 4 | 4 | none | 5, 6, 7 | 1, 2, 3, 4 |
| 5 | 5 | none | 6, 7 | 1, 2, 3, 4, 5 |
| 6 | 6 | none | 7 | 1, 2, 3, 4, 5, 6 |
| 7 | 7 | none | empty | 1, 2, 3, 4, 5, 6, 7 |

The order is **1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7**. BFS finishes one whole level
before starting the next level.

## 3.4 BFS on Example 2 (cycle)

Start at node 1.

- Node 1 is connected to 2 and 6, so the queue becomes 2, 6.
- Node 2 is popped first and adds 3.
- Node 6 is popped next and adds 5.
- Node 3 adds 4.
- Nodes 5 and 4 add nothing new.

Order: **1 -> 2 -> 6 -> 3 -> 5 -> 4**.

The visited set stops the algorithm from adding a node twice when the cycle
sends it back to an old node.

## 3.5 BFS on Example 3 (two parts)

Start at node 1. The reachable part is 1, 2, 3, 4.

Order: **1 -> 2 -> 3 -> 4**.

Nodes 5, 6, and 7 are in a separate part of the graph, so BFS cannot reach them.
The app shows them as unreachable.

If the start node is 5, the order becomes **5 -> 6 -> 7**.

## 3.6 Complexity of BFS

- Every node enters the queue at most once.
- Every edge is checked at most twice in an undirected graph.
- Time: O(V + E).
- Extra space: O(V) for the queue, visited set, order, and steps.

## 3.7 Five likely questions - Part 3

**1. Why does BFS use a queue?**

A queue is FIFO. Nodes discovered first are processed first, so BFS finishes
all nodes at one distance before moving to the next distance.

**2. Why do we mark a node as visited when it is added to the queue?**

It prevents the same node from being added many times and prevents infinite
loops in a graph with cycles.

**3. Does BFS find the shortest path?**

In an unweighted graph, yes: it finds the path with the fewest edges. In a
weighted graph, BFS ignores the weights, so a weighted algorithm such as
Dijkstra is needed for the shortest distance.

**4. What happens if the graph has two separate parts?**

BFS visits only the part connected to the start node. The queue becomes empty
and the other nodes stay unvisited.

**5. Why is BFS O(V + E)?**

Each node is processed once, and each edge is examined a constant number of
times. The total work is proportional to the number of nodes plus the number of
edges.

---

# Part 4 - Depth-First Search (DFS) and the Comparison

## 4.1 The everyday idea

DFS is like walking through a maze:

1. Choose one road.
2. Go as deep as possible.
3. If you reach a dead end, go back to the last junction.
4. Try the next road.
5. Repeat until every reachable node is visited.

DFS uses **recursion**. Python's call stack remembers where to return after a
branch finishes. That return is called **backtracking**.

## 4.2 The DFS code

The important part is:

```python
def visit(node):
    visited.add(node)
    order.append(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            visit(neighbor)
```

Each call stays on the stack while it explores its branch. When the call
returns, the previous call continues with the next neighbor.

## 4.3 DFS trace on Example 1

Neighbors are checked in sorted order.

```text
Visit 1, go to 2
Visit 2, go to 4
4 is a leaf, go back to 2
Visit 5
5 is a leaf, go back to 2, then back to 1
Visit 3, go to 6
6 is a leaf, go back to 3
Visit 7
```

Order: **1 -> 2 -> 4 -> 5 -> 3 -> 6 -> 7**.

The app's "Current path" line shows the recursion path while the animation
runs.

## 4.4 DFS on Example 2 (cycle)

Start at node 1. DFS follows the first unvisited neighbor each time:

**1 -> 2 -> 3 -> 4 -> 5 -> 6**.

The cycle would normally lead back to 1, but 1 is already in the visited set.

## 4.5 DFS complexity

- Every node is visited at most once.
- Every edge is examined at most twice.
- Time: O(V + E).
- Extra space: O(V) for the recursion stack, visited set, order, and path.

## 4.6 BFS vs DFS

| Question | BFS | DFS |
| --- | --- | --- |
| Data structure | Queue | Recursion / stack |
| Order | Level by level | Deep first |
| Shortest path in an unweighted graph | Yes, fewest edges | No |
| Can use weights? | No | No |
| Time | O(V + E) | O(V + E) |
| Extra space | O(V) | O(V) |
| Example 1 order | 1,2,3,4,5,6,7 | 1,2,4,5,3,6,7 |
| Example 2 order | 1,2,6,3,5,4 | 1,2,3,4,5,6 |

## 4.7 Full algorithm comparison

| Algorithm | Main idea | Time | Extra space |
| --- | --- | --- | --- |
| Bubble Sort | Swap neighbors | O(n^2) | O(1) |
| Insertion Sort | Insert into a sorted part | O(n^2) | O(1) |
| Merge Sort | Split, sort, merge | O(n log n) | O(n) |
| BFS | Queue, level by level | O(V + E) | O(V) |
| DFS | Recursion, deep first | O(V + E) | O(V) |

## 4.8 Four-person presentation plan

| Member | Part | Main job |
| --- | --- | --- |
| Member 1 | Part 1 | Project idea, algorithm definition, Big-O, Bubble Sort |
| Member 2 | Part 2 | Insertion Sort, Merge Sort, and the operation counts |
| Member 3 | Part 3 | Graph model, BFS, queue, and the three examples |
| Member 4 | Part 4 | DFS, BFS versus DFS, live demo, and conclusion |

Each member can speak for about 3 minutes. Leave 2-3 minutes for the live demo
and questions.

## 4.9 A short live demo

1. Open `main.py` with F5.
2. Keep the default numbers `5, 2, 9, 1, 7, 3`.
3. Click **Run Sort** with Bubble Sort.
   - Point to the yellow comparison boxes.
   - Read the step message.
   - After it finishes, point to 14 comparisons, 8 moves, and the time.
4. Click **Compare All Sorts**.
   - Bubble Sort: O(n^2), many comparisons.
   - Insertion Sort: O(n^2), fewer comparisons on this input.
   - Merge Sort: O(n log n), more moves because it copies values.
5. Open **BFS and DFS**, choose **Example 1 - Tree**, start at 1.
6. Click **Run BFS** and point to the queue line.
   - "It visits 2 and 3 before 4, 5, 6, and 7."
7. Click **Run DFS** and point to the current path.
   - "It goes 1 -> 2 -> 4, then backtracks and visits 5."
8. Choose **Example 2 - Graph with a Cycle** and click **Compare BFS and DFS**.
9. Choose **Example 3 - Two Separate Parts** and show the unreachable nodes.
10. Open **Summary** for the final Big-O recap.

## 4.10 What to draw on the whiteboard

- **Bubble Sort:** a row of numbers and two arrows for the compared pair.
- **Insertion Sort:** a sorted left part and a key moving into place.
- **Merge Sort:** one list splitting into a tree, then merging back up.
- **BFS:** a queue table with "front" and "back" labels.
- **DFS:** a path going down and a curved arrow for backtracking.

Keep the main comparison visible:

```text
Bubble / Insertion = simple, O(n^2)
Merge Sort          = divide and conquer, O(n log n)
BFS                 = queue, level by level, O(V + E)
DFS                 = recursion, deep first, O(V + E)
```

## 4.11 Five likely questions - Part 4

**1. How does recursion create backtracking in DFS?**

Each call stays on Python's call stack while it explores a branch. When the
branch is finished, the call returns and the previous call continues with the
next neighbor. That return is backtracking.

**2. Is DFS guaranteed to find the shortest path?**

No. DFS takes the first available branch and may find a long route before a
short one. BFS is the better choice for the shortest path in an unweighted
graph.

**3. Why are BFS and DFS both O(V + E)?**

Each node is visited once, and each edge is checked a constant number of times.
The work grows with the number of nodes and edges.

**4. When should we use BFS instead of DFS?**

Use BFS for the shortest path in an unweighted graph or when level-by-level
order matters. Use DFS for exploring all paths, backtracking problems, and
situations where a deep search is natural.

**5. How does the app measure time?**

It calls `time.perf_counter()` before and after a clean algorithm run. The app
then runs the algorithm again to collect the animation steps, so the step
recording is not included in the reported time. The difference is converted to
milliseconds.

---

# Final Summary

- An algorithm is a clear step-by-step solution.
- Big-O describes how the work grows with input size.
- Bubble Sort and Insertion Sort are simple but O(n^2).
- Merge Sort uses divide and conquer and runs in O(n log n).
- BFS uses a queue and visits level by level.
- DFS uses recursion and goes deep first.
- BFS and DFS both run in O(V + E).
- BFS finds the shortest path in an unweighted graph; DFS does not.
- The app makes the differences visible through step-by-step animation,
  operation counts, and timing.
