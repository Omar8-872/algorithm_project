# Algorithm Summary Project

A simple Tkinter learning app for beginner Algorithms students. The student can
enter numbers, watch sorting algorithms run one step at a time, and see BFS and
DFS traverse small numbered graphs.

The app also shows the time each algorithm takes, a comparison table, and a
short summary of the algorithms and their Big-O costs.

Programmed for the Algorithms course of Dr. Ayman Youssef Mahgoub.

## What is inside

| Tab | What the student can do |
| --- | --- |
| Sorting | Enter 2-10 whole numbers and watch Bubble Sort, Insertion Sort, or Merge Sort. |
| BFS and DFS | Pick a fixed example graph, choose a start node, and watch BFS or DFS visit the nodes. |
| Summary | Read short definitions, Big-O costs, and the BFS versus DFS comparison. |

## Requirements

- Python 3.8 or newer
- Tkinter, which is included with most Python installations

No pip packages are needed. The project uses only the standard library:
`tkinter`, `tkinter.ttk`, `collections`, and `time`.

On Ubuntu, if Tkinter is missing, install it with:

```bash
sudo apt install python3-tk
```

## How to run

Open a terminal in this folder:

```bash
cd /mnt/Storage/projects/PROJECTS/algorithm_project
python3 main.py
```

Or open the folder in VS Code, install the Python extension, and press **F5**.
The included `.vscode/launch.json` starts `main.py` with Python 3.

## Project files

```text
algorithm_project/
|-- algorithms.py   # sorting, BFS, DFS, and a small test block
|-- main.py         # the Tkinter window, drawing, and animation
|-- README.md       # this file
|-- STUDY_GUIDE.md  # beginner revision notes and presentation plan
`-- .vscode/
    |-- launch.json
    `-- settings.json
```

## Sorting tab

1. Type whole numbers separated by commas or spaces, for example:
   `5, 2, 9, 1, 7, 3`
2. Choose **Bubble Sort**, **Insertion Sort**, or **Merge Sort**.
3. Click **Run Sort**.
4. Watch the numbers change color and read the explanation for each step.
5. Click **Compare All Sorts** to see the comparisons, moves, and time for all
   three algorithms.
6. Click **Reset** to put the default example back.

The blue boxes are the current values. The yellow boxes are the values being
compared or merged. The green boxes show the final sorted list.

### Input rules

- Use whole numbers only: `5`, `-2`, `0`, and `10` are allowed.
- Use between 2 and 10 numbers so the boxes fit on the screen.
- Duplicate numbers are allowed.

## BFS and DFS tab

1. Choose one of the three fixed examples.
2. Choose the start node.
3. Click **Run BFS** or **Run DFS**.
4. Watch each node change color as it is visited.
5. Read the queue or current path under the graph.
6. Click **Compare BFS and DFS** to see both visit orders and times.

The green border marks the start node. Gold nodes are already visited. The
orange node is the current node.

### The three examples

| Example | What it teaches |
| --- | --- |
| Example 1 - Tree | BFS visits level by level; DFS goes deep first. |
| Example 2 - Graph with a Cycle | The visited set stops the algorithm from visiting a node twice. |
| Example 3 - Two Separate Parts | BFS and DFS only visit the part of the graph connected to the start node. |

Useful expected orders:

```text
Example 1, start 1
BFS: 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7
DFS: 1 -> 2 -> 4 -> 5 -> 3 -> 6 -> 7

Example 2, start 1
BFS: 1 -> 2 -> 6 -> 3 -> 5 -> 4
DFS: 1 -> 2 -> 3 -> 4 -> 5 -> 6

Example 3, start 1
BFS: 1 -> 2 -> 3 -> 4
DFS: 1 -> 2 -> 4 -> 3
Unreachable: 5, 6, 7
```

## Big-O summary

| Algorithm | Best time | Average time | Worst time | Extra space |
| --- | --- | --- | --- | --- |
| Bubble Sort | O(n) | O(n^2) | O(n^2) | O(1) |
| Insertion Sort | O(n) | O(n^2) | O(n^2) | O(1) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) |
| BFS | O(V + E) | O(V + E) | O(V + E) | O(V) |
| DFS | O(V + E) | O(V + E) | O(V + E) | O(V) |

`n` is the number of values, `V` is the number of graph nodes, and `E` is the
number of graph edges.

Bubble Sort and Insertion Sort have an O(n) best case when the list is already
sorted. Bubble Sort stops after a pass with no swaps; Insertion Sort's inner
loop stops immediately for each key.

## What "Moves" means

The **Moves** column counts data writes:

- Bubble Sort: a swap counts as one move.
- Insertion Sort: each shift and the final placement count as moves.
- Merge Sort: each value written during a merge counts as a move.

This number is useful for comparing the amount of work, but it is not the same
as time. A move can be cheap or expensive depending on the computer.

## How time is measured

The app uses `time.perf_counter()` around a clean algorithm run. A second run
collects the steps used by the animation, so the recorded animation work is not
included in the reported time.

Times are shown in milliseconds (ms) with four decimal places. Small inputs
finish very quickly, so most values are below 1 ms. The exact value can change
between runs because the operating system is also doing other work.

## Test the algorithms

Run the small test block inside `algorithms.py`:

```bash
python3 algorithms.py
```

It checks the three sorting algorithms against Python's `sorted()` function and
checks the BFS and DFS orders on a small tree.

## Short demo for a presentation

1. Open the Sorting tab with the default numbers.
2. Run **Bubble Sort** and point to the comparisons and swaps.
3. Click **Compare All Sorts** and compare the times and move counts.
4. Open the BFS and DFS tab and choose **Example 1 - Tree**.
5. Run **BFS** and say: "It visits one level at a time."
6. Run **DFS** and say: "It follows one branch as deep as possible."
7. Choose **Example 2 - Graph with a Cycle** and click **Compare BFS and DFS**.
8. Choose **Example 3 - Two Separate Parts** and show the unreachable nodes.
9. Open the Summary tab for the final Big-O recap.

More presentation notes are in `STUDY_GUIDE.md`.

## Troubleshooting

**`ModuleNotFoundError: No module named 'tkinter'`**

Install Tkinter:

```bash
sudo apt install python3-tk
```

**The window does not open**

Make sure you are running the command from the project folder, or use the full
path:

```bash
python3 /mnt/Storage/projects/PROJECTS/algorithm_project/main.py
```

**F5 does not start the app**

Install the Python extension in VS Code. Also check that the selected
interpreter is `/usr/bin/python3`, or change
`.vscode/settings.json` to match your Python location.

**The numbers do not run**

Check that the input contains only whole numbers, separated by commas or
spaces, with at least 2 and at most 10 values.
