"""Algorithm Summary Project - a simple learning app for beginner students.

This window lets the student:
1. Enter numbers and watch Bubble Sort, Insertion Sort, or Merge Sort.
2. Pick a small example graph and watch BFS or DFS visit the nodes.
3. Compare the algorithms and see how long each one takes.

The project uses only the Python standard library.
"""

import time
import tkinter as tk
from tkinter import messagebox, ttk

from algorithms import bfs, bubble_sort, dfs, insertion_sort, merge_sort


# ---------------------------------------------------------------------------
# Colors and general settings
# ---------------------------------------------------------------------------
WINDOW_TITLE = "Algorithm Summary Project"

BG = "#eef4fb"
CARD = "#ffffff"
TEXT = "#1f2937"
MUTED = "#64748b"
BORDER = "#cbd5e1"
ACCENT = "#2563eb"
ACCENT_DARK = "#1d4ed8"
SECONDARY = "#e2e8f0"
SECONDARY_DARK = "#cbd5e1"
GREEN = "#16a34a"
GOLD = "#f59e0b"
ORANGE = "#f97316"
RED = "#dc2626"

DEFAULT_NUMBERS = [5, 2, 9, 1, 7, 3]

# Fixed example graphs. Node numbers are also the input "numbers" for BFS/DFS.
EXAMPLE_GRAPHS = [
    {
        "name": "Example 1 - Tree",
        "nodes": [1, 2, 3, 4, 5, 6, 7],
        "edges": [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7)],
        "positions": {
            1: (380, 55),
            2: (230, 155),
            3: (530, 155),
            4: (130, 285),
            5: (330, 285),
            6: (430, 285),
            7: (630, 285),
        },
    },
    {
        "name": "Example 2 - Graph with a Cycle",
        "nodes": [1, 2, 3, 4, 5, 6],
        "edges": [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1), (2, 6)],
        "positions": {
            1: (380, 55),
            2: (588, 122),
            3: (588, 248),
            4: (380, 310),
            5: (172, 248),
            6: (172, 122),
        },
    },
    {
        "name": "Example 3 - Two Separate Parts",
        "nodes": [1, 2, 3, 4, 5, 6, 7],
        "edges": [(1, 2), (1, 3), (2, 4), (5, 6), (6, 7)],
        "positions": {
            1: (200, 80),
            2: (100, 215),
            3: (300, 215),
            4: (200, 315),
            5: (540, 80),
            6: (450, 210),
            7: (630, 210),
        },
    },
]


SUMMARY_TEXT = """ALGORITHM SUMMARY
=================

An algorithm is a clear list of steps that solves a problem.
Big-O describes how the running time grows when the input gets bigger.

n = number of values
V = number of nodes in a graph
E = number of edges in a graph


SORTING ALGORITHMS
------------------

Bubble Sort
* Compare each pair of neighbors.
* Swap them when the left value is bigger.
* After one pass, the biggest value is at the end.
* Time: O(n^2) average and worst. Extra space: O(1).

Insertion Sort
* Build a sorted part on the left.
* Take the next number and shift bigger numbers to the right.
* Put the number in the empty place.
* Time: O(n^2) average and worst, O(n) best. Extra space: O(1).

Merge Sort
* Split the list into two halves.
* Sort each half recursively.
* Merge the two sorted halves into one sorted list.
* Time: O(n log n) in all cases. Extra space: O(n).


GRAPH ALGORITHMS
----------------

BFS (Breadth-First Search)
* Use a queue: first in, first out.
* Visit the start, then all nodes one edge away, then two edges away.
* Time: O(V + E). Extra space: O(V).

DFS (Depth-First Search)
* Use recursion.
* Go as deep as possible, then go back and try another path.
* Time: O(V + E). Extra space: O(V) for the recursion stack.

BFS vs DFS
* BFS: level by level, uses a queue, good for the shortest path in an
  unweighted graph.
* DFS: deep first, uses recursion or a stack, good for exploring paths.


HOW THIS APP MEASURES TIME
--------------------------
The app uses time.perf_counter() around a clean algorithm run. A second run
collects the steps used by the animation, so step recording is not included in
the reported time. The result is shown in milliseconds (ms). Small inputs are
very fast, so most values are below 1 ms.

Run one algorithm to see its animation. Use the Compare buttons to see a table
with the time, comparisons, and moves for each algorithm.
"""


# ---------------------------------------------------------------------------
# Small helper functions
# ---------------------------------------------------------------------------
def make_graph(example):
    """Turn a list of edges into a dictionary of neighbors."""
    graph = {}

    for node in example["nodes"]:
        graph[node] = []

    for first, second in example["edges"]:
        graph[first].append(second)
        graph[second].append(first)

    for node in graph:
        graph[node].sort()

    return graph


def format_numbers(numbers):
    """Return a list as readable text, for example [5, 2, 9]."""
    return "[" + ", ".join(str(number) for number in numbers) + "]"


def format_time(milliseconds):
    """Show a time in milliseconds with four decimal places."""
    return f"{milliseconds:.4f} ms"


def make_button(parent, text, command, primary=False):
    """Create a flat button with two simple styles."""
    if primary:
        background = ACCENT
        foreground = "white"
        active_background = ACCENT_DARK
    else:
        background = SECONDARY
        foreground = TEXT
        active_background = SECONDARY_DARK

    return tk.Button(
        parent,
        text=text,
        command=command,
        font=("Helvetica", 11, "bold"),
        bg=background,
        fg=foreground,
        activebackground=active_background,
        activeforeground=foreground,
        relief="flat",
        bd=0,
        padx=16,
        pady=8,
        cursor="hand2",
    )


# ---------------------------------------------------------------------------
# The main window
# ---------------------------------------------------------------------------
class AlgorithmApp:
    """One simple class that builds and controls the whole window."""

    def __init__(self, root):
        self.root = root
        self.root.title(WINDOW_TITLE)
        self.root.geometry("1100x880")
        self.root.minsize(1000, 850)
        self.root.configure(bg=BG)

        # Sorting state
        self.sort_job = None
        self.sort_delay = 280
        self.sort_index = 0
        self.sort_steps = []
        self.sort_result = []
        self.sort_comparisons = 0
        self.sort_moves = 0
        self.sort_time = 0.0
        self.sort_buttons = []

        # Graph state
        self.graph_job = None
        self.graph_delay = 500
        self.example_index = 0
        self.example = None
        self.graph = {}
        self.graph_index = 0
        self.graph_steps = []
        self.graph_order = []
        self.graph_visited = []
        self.graph_algorithm = ""
        self.graph_start = None
        self.graph_time = 0.0
        self.graph_buttons = []

        self.make_header()
        self.make_tabs()

        self.show_sort_numbers(DEFAULT_NUMBERS)
        self.load_example(0)

        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    # -----------------------------------------------------------------------
    # Window layout
    # -----------------------------------------------------------------------
    def make_header(self):
        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=24, pady=(16, 2))

        title = tk.Label(
            header,
            text=WINDOW_TITLE,
            font=("Helvetica", 22, "bold"),
            bg=BG,
            fg=TEXT,
        )
        title.pack(anchor="w")

        subtitle = tk.Label(
            header,
            text="A simple way to study sorting, BFS, and DFS step by step.",
            font=("Helvetica", 11),
            bg=BG,
            fg=MUTED,
        )
        subtitle.pack(anchor="w", pady=(2, 0))

    def make_tabs(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TNotebook", background=BG, borderwidth=0)
        style.configure(
            "TNotebook.Tab",
            font=("Helvetica", 11, "bold"),
            padding=[18, 8],
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", CARD)],
            foreground=[("selected", ACCENT)],
        )

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=18, pady=(8, 14))

        self.sort_tab = tk.Frame(self.notebook, bg=BG, padx=20, pady=14)
        self.graph_tab = tk.Frame(self.notebook, bg=BG, padx=20, pady=14)
        self.summary_tab = tk.Frame(self.notebook, bg=BG, padx=20, pady=14)

        self.notebook.add(self.sort_tab, text="Sorting")
        self.notebook.add(self.graph_tab, text="BFS and DFS")
        self.notebook.add(self.summary_tab, text="Summary")

        self.make_sort_tab()
        self.make_graph_tab()
        self.make_summary_tab()

    def make_sort_tab(self):
        title = tk.Label(
            self.sort_tab,
            text="Sorting Algorithms",
            font=("Helvetica", 18, "bold"),
            bg=BG,
            fg=TEXT,
        )
        title.pack(anchor="w")

        subtitle = tk.Label(
            self.sort_tab,
            text="Enter whole numbers, choose an algorithm, and watch one step at a time.",
            font=("Helvetica", 10),
            bg=BG,
            fg=MUTED,
        )
        subtitle.pack(anchor="w", pady=(2, 10))

        input_card = tk.Frame(
            self.sort_tab,
            bg=CARD,
            highlightbackground=BORDER,
            highlightthickness=1,
        )
        input_card.pack(fill="x", pady=(0, 10))

        input_row = tk.Frame(input_card, bg=CARD)
        input_row.pack(fill="x", padx=14, pady=12)

        tk.Label(
            input_row,
            text="Numbers:",
            font=("Helvetica", 11, "bold"),
            bg=CARD,
            fg=TEXT,
        ).pack(side="left")

        self.numbers_entry = tk.Entry(
            input_row,
            width=34,
            font=("Helvetica", 12),
            relief="solid",
            bd=1,
            bg="#f8fafc",
            fg=TEXT,
        )
        self.numbers_entry.pack(side="left", padx=(8, 18), ipady=4)
        self.numbers_entry.insert(0, ", ".join(str(number) for number in DEFAULT_NUMBERS))

        tk.Label(
            input_row,
            text="Algorithm:",
            font=("Helvetica", 11, "bold"),
            bg=CARD,
            fg=TEXT,
        ).pack(side="left")

        self.sort_choice = ttk.Combobox(
            input_row,
            values=["Bubble Sort", "Insertion Sort", "Merge Sort"],
            state="readonly",
            width=17,
            font=("Helvetica", 11),
        )
        self.sort_choice.current(0)
        self.sort_choice.pack(side="left", padx=(8, 0))

        button_row = tk.Frame(self.sort_tab, bg=BG)
        button_row.pack(fill="x", pady=(0, 10))

        self.run_sort_button = make_button(
            button_row, "Run Sort", self.run_sort, primary=True
        )
        self.run_sort_button.pack(side="left")

        self.compare_sort_button = make_button(
            button_row, "Compare All Sorts", self.compare_sorts
        )
        self.compare_sort_button.pack(side="left", padx=8)

        self.reset_sort_button = make_button(button_row, "Reset", self.reset_sort)
        self.reset_sort_button.pack(side="left")

        self.sort_buttons = [
            self.run_sort_button,
            self.compare_sort_button,
            self.reset_sort_button,
        ]

        visual_card = tk.Frame(
            self.sort_tab,
            bg=CARD,
            highlightbackground=BORDER,
            highlightthickness=1,
        )
        visual_card.pack(fill="x", pady=(0, 10))

        self.number_row = tk.Frame(visual_card, bg=CARD)
        self.number_row.pack(pady=(12, 8))

        self.sort_message = tk.Label(
            visual_card,
            text="Enter numbers and click Run Sort.",
            font=("Helvetica", 11),
            bg=CARD,
            fg=TEXT,
            wraplength=900,
            justify="left",
        )
        self.sort_message.pack(padx=16, pady=(0, 6))

        self.sort_stats = tk.Label(
            visual_card,
            text="Comparisons: 0   Moves: 0   Time: --",
            font=("Helvetica", 10),
            bg=CARD,
            fg=MUTED,
        )
        self.sort_stats.pack(pady=(0, 10))

        log_title = tk.Label(
            self.sort_tab,
            text="Step log",
            font=("Helvetica", 11, "bold"),
            bg=BG,
            fg=TEXT,
        )
        log_title.pack(anchor="w", pady=(0, 4))

        log_frame = tk.Frame(
            self.sort_tab,
            bg=CARD,
            highlightbackground=BORDER,
            highlightthickness=1,
        )
        log_frame.pack(fill="both", expand=True)

        self.sort_log = tk.Text(
            log_frame,
            height=6,
            wrap="word",
            font=("Courier", 10),
            bg="#f8fafc",
            fg=TEXT,
            relief="flat",
            padx=10,
            pady=8,
        )
        sort_scroll = ttk.Scrollbar(
            log_frame, orient="vertical", command=self.sort_log.yview
        )
        self.sort_log.configure(yscrollcommand=sort_scroll.set)
        self.sort_log.pack(side="left", fill="both", expand=True)
        sort_scroll.pack(side="right", fill="y")
        self.sort_log.config(state="disabled")

        self.set_text(self.sort_log, "Ready. Enter numbers and choose an algorithm.")

    def make_graph_tab(self):
        title = tk.Label(
            self.graph_tab,
            text="BFS and DFS Graph Traversal",
            font=("Helvetica", 18, "bold"),
            bg=BG,
            fg=TEXT,
        )
        title.pack(anchor="w")

        subtitle = tk.Label(
            self.graph_tab,
            text="Choose a fixed example. The numbers are the graph nodes.",
            font=("Helvetica", 10),
            bg=BG,
            fg=MUTED,
        )
        subtitle.pack(anchor="w", pady=(2, 10))

        control_card = tk.Frame(
            self.graph_tab,
            bg=CARD,
            highlightbackground=BORDER,
            highlightthickness=1,
        )
        control_card.pack(fill="x", pady=(0, 8))

        control_row = tk.Frame(control_card, bg=CARD)
        control_row.pack(fill="x", padx=12, pady=10)

        tk.Label(
            control_row,
            text="Example:",
            font=("Helvetica", 10, "bold"),
            bg=CARD,
            fg=TEXT,
        ).pack(side="left")

        self.example_box = ttk.Combobox(
            control_row,
            values=[example["name"] for example in EXAMPLE_GRAPHS],
            state="readonly",
            width=29,
            font=("Helvetica", 10),
        )
        self.example_box.current(0)
        self.example_box.pack(side="left", padx=(6, 14))
        self.example_box.bind("<<ComboboxSelected>>", self.on_example_change)

        tk.Label(
            control_row,
            text="Start node:",
            font=("Helvetica", 10, "bold"),
            bg=CARD,
            fg=TEXT,
        ).pack(side="left")

        self.start_box = ttk.Combobox(
            control_row,
            values=[],
            state="readonly",
            width=5,
            font=("Helvetica", 10),
        )
        self.start_box.pack(side="left", padx=(6, 14))
        self.start_box.bind("<<ComboboxSelected>>", self.on_start_change)

        self.run_bfs_button = make_button(
            control_row, "Run BFS", self.run_bfs, primary=True
        )
        self.run_bfs_button.pack(side="left")

        self.run_dfs_button = make_button(
            control_row, "Run DFS", self.run_dfs, primary=True
        )
        self.run_dfs_button.pack(side="left", padx=6)

        self.compare_graph_button = make_button(
            control_row, "Compare BFS and DFS", self.compare_graphs
        )
        self.compare_graph_button.pack(side="left", padx=6)

        self.graph_buttons = [
            self.run_bfs_button,
            self.run_dfs_button,
            self.compare_graph_button,
        ]

        canvas_card = tk.Frame(
            self.graph_tab,
            bg=CARD,
            highlightbackground=BORDER,
            highlightthickness=1,
        )
        canvas_card.pack(fill="x")

        self.canvas = tk.Canvas(
            canvas_card,
            width=760,
            height=350,
            bg=CARD,
            highlightthickness=0,
        )
        self.canvas.pack(pady=(8, 0))

        legend = tk.Label(
            canvas_card,
            text="Green border = start node.   Gold = visited.   Orange = current node.",
            font=("Helvetica", 9),
            bg=CARD,
            fg=MUTED,
        )
        legend.pack(pady=(0, 8))

        self.graph_message = tk.Label(
            self.graph_tab,
            text="Choose an example and run BFS or DFS.",
            font=("Helvetica", 10, "bold"),
            bg=BG,
            fg=TEXT,
            wraplength=960,
            justify="left",
        )
        self.graph_message.pack(anchor="w", pady=(6, 2))

        self.graph_detail = tk.Label(
            self.graph_tab,
            text="",
            font=("Courier", 9),
            bg=BG,
            fg=ACCENT,
            wraplength=960,
            justify="left",
        )
        self.graph_detail.pack(anchor="w")

        self.graph_result = tk.Label(
            self.graph_tab,
            text="",
            font=("Helvetica", 10, "bold"),
            bg=BG,
            fg=TEXT,
            wraplength=960,
            justify="left",
        )
        self.graph_result.pack(anchor="w", pady=(2, 0))

        self.graph_note = tk.Label(
            self.graph_tab,
            text="",
            font=("Helvetica", 9),
            bg=BG,
            fg=MUTED,
            wraplength=960,
            justify="left",
        )
        self.graph_note.pack(anchor="w")

        log_frame = tk.Frame(
            self.graph_tab,
            bg=CARD,
            highlightbackground=BORDER,
            highlightthickness=1,
        )
        log_frame.pack(fill="both", expand=True, pady=(6, 0))

        self.graph_log = tk.Text(
            log_frame,
            height=4,
            wrap="word",
            font=("Courier", 9),
            bg="#f8fafc",
            fg=TEXT,
            relief="flat",
            padx=10,
            pady=6,
        )
        graph_scroll = ttk.Scrollbar(
            log_frame, orient="vertical", command=self.graph_log.yview
        )
        self.graph_log.configure(yscrollcommand=graph_scroll.set)
        self.graph_log.pack(side="left", fill="both", expand=True)
        graph_scroll.pack(side="right", fill="y")
        self.graph_log.config(state="disabled")

    def make_summary_tab(self):
        text_frame = tk.Frame(
            self.summary_tab,
            bg=CARD,
            highlightbackground=BORDER,
            highlightthickness=1,
        )
        text_frame.pack(fill="both", expand=True)

        self.summary_text = tk.Text(
            text_frame,
            wrap="word",
            font=("Helvetica", 11),
            bg=CARD,
            fg=TEXT,
            relief="flat",
            padx=22,
            pady=18,
            spacing1=1,
            spacing3=2,
        )
        summary_scroll = ttk.Scrollbar(
            text_frame, orient="vertical", command=self.summary_text.yview
        )
        self.summary_text.configure(yscrollcommand=summary_scroll.set)
        self.summary_text.pack(side="left", fill="both", expand=True)
        summary_scroll.pack(side="right", fill="y")

        self.summary_text.insert("1.0", SUMMARY_TEXT)
        self.summary_text.config(state="disabled")

    # -----------------------------------------------------------------------
    # Text widget helpers
    # -----------------------------------------------------------------------
    def set_text(self, widget, text):
        """Replace all text in a read-only Text widget."""
        widget.config(state="normal")
        widget.delete("1.0", tk.END)
        widget.insert(tk.END, text)
        widget.config(state="disabled")

    def append_text(self, widget, text):
        """Add one line to a read-only Text widget."""
        widget.config(state="normal")
        widget.insert(tk.END, text + "\n")
        widget.see(tk.END)
        widget.config(state="disabled")

    # -----------------------------------------------------------------------
    # Sorting tab
    # -----------------------------------------------------------------------
    def show_sort_numbers(self, numbers, highlight=None, all_sorted=False):
        """Draw the number boxes below the input row."""
        for child in self.number_row.winfo_children():
            child.destroy()

        if highlight is None:
            highlight = []

        if not numbers:
            empty = tk.Label(
                self.number_row,
                text="No numbers",
                font=("Helvetica", 11),
                bg=CARD,
                fg=MUTED,
            )
            empty.pack()
            return

        for index, number in enumerate(numbers):
            if all_sorted:
                background = "#bbf7d0"
            elif index in highlight:
                background = "#fde68a"
            else:
                background = "#dbeafe"

            label = tk.Label(
                self.number_row,
                text=str(number),
                width=4,
                font=("Helvetica", 16, "bold"),
                bg=background,
                fg=TEXT,
                relief="ridge",
                bd=1,
                padx=2,
                pady=6,
            )
            label.pack(side="left", padx=4)

    def read_numbers(self):
        """Read and check the numbers typed by the student."""
        text = self.numbers_entry.get().strip()

        if text == "":
            messagebox.showwarning("Input", "Please enter some whole numbers.")
            return None

        parts = text.replace(",", " ").split()
        numbers = []

        for part in parts:
            try:
                numbers.append(int(part))
            except ValueError:
                messagebox.showerror(
                    "Input",
                    f'"{part}" is not a whole number. Use numbers like 5, 2, 9.',
                )
                return None

        if len(numbers) < 2:
            messagebox.showwarning("Input", "Please enter at least 2 numbers.")
            return None

        if len(numbers) > 10:
            messagebox.showwarning(
                "Input", "Please enter at most 10 numbers so the boxes fit."
            )
            return None

        return numbers

    def set_sort_controls(self, state):
        """Enable or disable the sorting controls."""
        for button in self.sort_buttons:
            button.config(state=state)

        if state == "normal":
            self.numbers_entry.config(state="normal")
            self.sort_choice.config(state="readonly")
        else:
            self.numbers_entry.config(state="disabled")
            self.sort_choice.config(state="disabled")

    def run_sort(self):
        """Run the selected sorting algorithm and start the animation."""
        numbers = self.read_numbers()
        if numbers is None:
            return

        name = self.sort_choice.get()

        if name == "Bubble Sort":
            function = bubble_sort
        elif name == "Insertion Sort":
            function = insertion_sort
        else:
            name = "Merge Sort"
            function = merge_sort

        # Time a clean run first. The second run records the animation steps.
        start_time = time.perf_counter()
        function(numbers, record=False)
        elapsed = (time.perf_counter() - start_time) * 1000
        result, steps, comparisons, moves = function(numbers, record=True)

        self.sort_steps = steps
        self.sort_result = result
        self.sort_comparisons = comparisons
        self.sort_moves = moves
        self.sort_time = elapsed
        self.sort_index = 0

        self.set_text(self.sort_log, "")
        self.append_text(self.sort_log, f"Running {name} on {format_numbers(numbers)}")
        self.append_text(self.sort_log, "")

        self.show_sort_numbers(numbers)
        self.sort_message.config(text=f"Running {name}...")
        self.sort_stats.config(
            text=f"Comparisons: 0   Moves: 0   Time: {format_time(elapsed)}"
        )
        self.set_sort_controls("disabled")

        self.sort_job = self.root.after(350, self.show_sort_step)

    def show_sort_step(self):
        """Show one recorded sorting step, then schedule the next one."""
        if self.sort_index >= len(self.sort_steps):
            self.finish_sort()
            return

        step = self.sort_steps[self.sort_index]
        step_number = self.sort_index + 1

        self.show_sort_numbers(step["numbers"], step["highlight"])
        self.sort_message.config(text=f"Step {step_number}: {step['message']}")
        self.sort_stats.config(
            text=(
                f"Comparisons: {step['comparisons']}   "
                f"Moves: {step['moves']}   "
                f"Time: {format_time(self.sort_time)}"
            )
        )
        self.append_text(self.sort_log, f"Step {step_number}: {step['message']}")

        self.sort_index += 1
        self.sort_job = self.root.after(self.sort_delay, self.show_sort_step)

    def finish_sort(self):
        """Stop the animation and show the final result."""
        self.sort_job = None
        self.show_sort_numbers(self.sort_result, all_sorted=True)
        self.sort_message.config(text=f"Sorted: {format_numbers(self.sort_result)}")
        self.sort_stats.config(
            text=(
                f"Comparisons: {self.sort_comparisons}   "
                f"Moves: {self.sort_moves}   "
                f"Time: {format_time(self.sort_time)}"
            )
        )
        self.append_text(self.sort_log, "")
        self.append_text(
            self.sort_log,
            (
                f"Finished. Comparisons: {self.sort_comparisons}, "
                f"moves: {self.sort_moves}, time: {format_time(self.sort_time)}"
            ),
        )
        self.set_sort_controls("normal")

    def compare_sorts(self):
        """Run all three sorts once and show a table."""
        numbers = self.read_numbers()
        if numbers is None:
            return

        algorithms = [
            ("Bubble Sort", bubble_sort),
            ("Insertion Sort", insertion_sort),
            ("Merge Sort", merge_sort),
        ]

        rows = []

        for name, function in algorithms:
            start_time = time.perf_counter()
            result, steps, comparisons, moves = function(numbers, record=False)
            elapsed = (time.perf_counter() - start_time) * 1000
            rows.append((name, result, comparisons, moves, elapsed))

        self.set_text(self.sort_log, "")
        self.append_text(self.sort_log, "COMPARE ALL SORTS")
        self.append_text(self.sort_log, f"Numbers: {format_numbers(numbers)}")
        self.append_text(self.sort_log, "")
        self.append_text(
            self.sort_log,
            f"{'Algorithm':<16}{'Comparisons':>12}{'Moves':>8}{'Time (ms)':>12}",
        )
        self.append_text(self.sort_log, "-" * 48)

        for name, result, comparisons, moves, elapsed in rows:
            self.append_text(
                self.sort_log,
                f"{name:<16}{comparisons:>12}{moves:>8}{elapsed:>12.4f}",
            )

        self.append_text(self.sort_log, "")
        self.append_text(
            self.sort_log, f"Sorted result: {format_numbers(rows[0][1])}"
        )

        self.show_sort_numbers(rows[0][1], all_sorted=True)
        self.sort_message.config(
            text="Comparison complete. All three algorithms made the same sorted list."
        )
        self.sort_stats.config(text="Times are measured once for this input.")

    def reset_sort(self):
        """Put the default numbers back and clear the results."""
        self.set_sort_controls("normal")
        self.numbers_entry.delete(0, tk.END)
        self.numbers_entry.insert(0, ", ".join(str(number) for number in DEFAULT_NUMBERS))
        self.sort_choice.current(0)
        self.show_sort_numbers(DEFAULT_NUMBERS)
        self.sort_message.config(text="Enter numbers and click Run Sort.")
        self.sort_stats.config(text="Comparisons: 0   Moves: 0   Time: --")
        self.set_text(self.sort_log, "Ready. Enter numbers and choose an algorithm.")

    # -----------------------------------------------------------------------
    # Graph tab
    # -----------------------------------------------------------------------
    def load_example(self, index):
        """Load one fixed example graph and reset the graph tab."""
        self.example_index = index
        self.example = EXAMPLE_GRAPHS[index]
        self.graph = make_graph(self.example)

        self.example_box.current(index)
        node_values = [str(node) for node in self.example["nodes"]]
        self.start_box.config(values=node_values)
        self.start_box.set(node_values[0])

        self.graph_message.config(text="Choose an example and run BFS or DFS.")
        self.graph_detail.config(text="")
        self.graph_result.config(text="")
        self.graph_note.config(text="")
        self.draw_graph([], None)
        self.set_text(
            self.graph_log,
            f"{self.example['name']} loaded. Start node: {node_values[0]}.",
        )

    def on_example_change(self, event):
        """The student chose another example graph."""
        if self.graph_job is not None:
            return
        self.load_example(self.example_box.current())

    def on_start_change(self, event):
        """The student chose another start node."""
        if self.graph_job is not None:
            return

        self.graph_message.config(text="Start node changed. Run BFS or DFS.")
        self.graph_detail.config(text="")
        self.graph_result.config(text="")
        self.graph_note.config(text="")
        self.draw_graph([], None)
        self.append_text(self.graph_log, f"Start node changed to {self.start_box.get()}.")

    def draw_graph(self, visited, current):
        """Draw the fixed graph with optional visit colors."""
        self.canvas.delete("all")

        if visited is None:
            visited = []

        positions = self.example["positions"]

        # Draw the roads first so the circles cover their ends.
        for first, second in self.example["edges"]:
            x1, y1 = positions[first]
            x2, y2 = positions[second]
            self.canvas.create_line(
                x1, y1, x2, y2, fill="#cbd5e1", width=3
            )

        start_node = int(self.start_box.get()) if self.start_box.get() else None

        for node in self.example["nodes"]:
            x, y = positions[node]

            if node in visited:
                fill = "#fde68a"
            else:
                fill = "#ffffff"

            if node == current:
                fill = "#fdba74"

            if node == start_node:
                outline = GREEN
                outline_width = 4
            else:
                outline = "#64748b"
                outline_width = 2

            self.canvas.create_oval(
                x - 23,
                y - 23,
                x + 23,
                y + 23,
                fill=fill,
                outline=outline,
                width=outline_width,
            )
            self.canvas.create_text(
                x,
                y,
                text=str(node),
                font=("Helvetica", 13, "bold"),
                fill=TEXT,
            )

    def set_graph_controls(self, state):
        """Enable or disable the graph controls."""
        for button in self.graph_buttons:
            button.config(state=state)

        if state == "normal":
            self.example_box.config(state="readonly")
            self.start_box.config(state="readonly")
        else:
            self.example_box.config(state="disabled")
            self.start_box.config(state="disabled")

    def start_graph_run(self, algorithm):
        """Shared code for Run BFS and Run DFS."""
        if not self.start_box.get():
            messagebox.showwarning("Start node", "Please choose a start node.")
            return

        start_node = int(self.start_box.get())

        if algorithm == "BFS":
            function = bfs
        else:
            function = dfs

        # Time a clean run first. The second run records the animation steps.
        start_time = time.perf_counter()
        function(self.graph, start_node, record=False)
        elapsed = (time.perf_counter() - start_time) * 1000
        order, steps = function(self.graph, start_node, record=True)

        self.graph_algorithm = algorithm
        self.graph_start = start_node
        self.graph_order = order
        self.graph_steps = steps
        self.graph_index = 0
        self.graph_visited = []
        self.graph_time = elapsed

        self.set_text(self.graph_log, "")
        self.append_text(
            self.graph_log,
            f"Running {algorithm} from node {start_node}.",
        )
        self.append_text(self.graph_log, "")

        self.graph_message.config(text=f"Running {algorithm}...")
        self.graph_detail.config(text="")
        self.graph_result.config(text="")
        self.graph_note.config(text="")
        self.draw_graph([], None)
        self.set_graph_controls("disabled")

        self.graph_job = self.root.after(350, self.show_graph_step)

    def run_bfs(self):
        """Run BFS on the selected example."""
        self.start_graph_run("BFS")

    def run_dfs(self):
        """Run DFS on the selected example."""
        self.start_graph_run("DFS")

    def show_graph_step(self):
        """Show one graph visit, then schedule the next one."""
        if self.graph_index >= len(self.graph_steps):
            self.finish_graph()
            return

        step = self.graph_steps[self.graph_index]
        node = step["node"]

        self.graph_visited.append(node)
        self.draw_graph(self.graph_visited, node)

        step_number = self.graph_index + 1
        self.graph_message.config(
            text=f"Step {step_number}: {step['message']}"
        )

        if self.graph_algorithm == "BFS":
            if step["queue"]:
                queue_text = ", ".join(str(item) for item in step["queue"])
                self.graph_detail.config(text=f"Queue: {queue_text}")
            else:
                self.graph_detail.config(text="Queue: empty")
        else:
            path_text = " -> ".join(str(item) for item in step["path"])
            self.graph_detail.config(text=f"Current path: {path_text}")

        self.append_text(
            self.graph_log, f"Step {step_number}: {step['message']}"
        )

        self.graph_index += 1
        self.graph_job = self.root.after(self.graph_delay, self.show_graph_step)

    def finish_graph(self):
        """Stop the graph animation and show the visit order."""
        self.graph_job = None
        self.draw_graph(self.graph_visited, None)

        order_text = " -> ".join(str(node) for node in self.graph_order)
        self.graph_result.config(text=f"Visited order: {order_text}")

        missing = [
            node for node in self.example["nodes"]
            if node not in self.graph_order
        ]

        note = f"Time: {format_time(self.graph_time)}"
        if missing:
            missing_text = ", ".join(str(node) for node in missing)
            note = note + f"   Unreachable: {missing_text}"

        self.graph_note.config(text=note)
        self.graph_message.config(text=f"{self.graph_algorithm} finished.")
        self.graph_detail.config(text="")
        self.append_text(self.graph_log, "")
        self.append_text(self.graph_log, f"Visited order: {order_text}")
        self.append_text(self.graph_log, f"Time: {format_time(self.graph_time)}")

        if missing:
            self.append_text(
                self.graph_log,
                "Unreachable nodes: " + ", ".join(str(node) for node in missing),
            )

        self.set_graph_controls("normal")

    def compare_graphs(self):
        """Run BFS and DFS once and show a small table."""
        if not self.start_box.get():
            messagebox.showwarning("Start node", "Please choose a start node.")
            return

        start_node = int(self.start_box.get())

        start_time = time.perf_counter()
        bfs_order, empty_steps = bfs(self.graph, start_node, record=False)
        bfs_time = (time.perf_counter() - start_time) * 1000

        start_time = time.perf_counter()
        dfs_order, empty_steps = dfs(self.graph, start_node, record=False)
        dfs_time = (time.perf_counter() - start_time) * 1000

        self.set_text(self.graph_log, "")
        self.append_text(self.graph_log, "COMPARE BFS AND DFS")
        self.append_text(
            self.graph_log,
            f"{'Algorithm':<14}{'Visited':>9}{'Time (ms)':>12}",
        )
        self.append_text(self.graph_log, "-" * 35)
        self.append_text(
            self.graph_log,
            f"{'BFS':<14}{len(bfs_order):>9}{bfs_time:>12.4f}",
        )
        self.append_text(
            self.graph_log,
            f"{'DFS':<14}{len(dfs_order):>9}{dfs_time:>12.4f}",
        )

        missing = [
            node for node in self.example["nodes"]
            if node not in bfs_order
        ]

        if missing:
            missing_text = ", ".join(str(node) for node in missing)
            self.graph_note.config(text=f"Unreachable: {missing_text}")
            self.append_text(
                self.graph_log, f"Unreachable nodes: {missing_text}"
            )
        else:
            self.graph_note.config(text="")

        self.draw_graph([], None)
        self.graph_message.config(
            text=(
                f"Compared BFS and DFS on {self.example['name']}, "
                f"start node {start_node}."
            )
        )
        self.graph_detail.config(
            text="Run BFS or DFS to watch the visits one at a time."
        )
        self.graph_result.config(
            text=(
                "BFS order: " + " -> ".join(str(node) for node in bfs_order)
                + "\nDFS order: "
                + " -> ".join(str(node) for node in dfs_order)
            )
        )

    # -----------------------------------------------------------------------
    # Window close
    # -----------------------------------------------------------------------
    def on_close(self):
        """Cancel any running animation before closing."""
        if self.sort_job is not None:
            try:
                self.root.after_cancel(self.sort_job)
            except tk.TclError:
                pass
            self.sort_job = None

        if self.graph_job is not None:
            try:
                self.root.after_cancel(self.graph_job)
            except tk.TclError:
                pass
            self.graph_job = None

        self.root.destroy()


# ---------------------------------------------------------------------------
# Start the window
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = AlgorithmApp(root)
    root.mainloop()
