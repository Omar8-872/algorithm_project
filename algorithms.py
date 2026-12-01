"""Simple algorithms used by the Algorithm Summary Project.

Every sorting function returns:
    sorted_numbers, steps, comparisons, moves

Every graph function returns:
    visit_order, steps

The steps are small dictionaries. The Tkinter window uses them to animate the
algorithm one action at a time.
"""

from collections import deque


# ---------------------------------------------------------------------------
# Sorting algorithms
# ---------------------------------------------------------------------------
def bubble_sort(numbers, record=True):
    """Sort a list with bubble sort and optionally record every comparison."""
    sorted_numbers = numbers[:]
    steps = []
    comparisons = 0
    moves = 0
    n = len(sorted_numbers)

    for i in range(n):
        swapped = False

        # The last i items are already in their final places.
        for j in range(n - 1 - i):
            comparisons += 1
            left = sorted_numbers[j]
            right = sorted_numbers[j + 1]

            if left > right:
                # Swap the two neighbors.
                sorted_numbers[j] = right
                sorted_numbers[j + 1] = left
                moves += 1
                swapped = True

            if record:
                if left > right:
                    message = (
                        f"Compare {left} and {right}: {left} > {right}, swap."
                    )
                else:
                    message = (
                        f"Compare {left} and {right}: {left} <= {right}, keep."
                    )

                steps.append({
                    "numbers": sorted_numbers[:],
                    "highlight": [j, j + 1],
                    "message": message,
                    "comparisons": comparisons,
                    "moves": moves,
                })

        # If a whole pass made no swaps, the list is already sorted.
        if not swapped:
            break

    return sorted_numbers, steps, comparisons, moves


def insertion_sort(numbers, record=True):
    """Sort a list with insertion sort, like sorting playing cards."""
    sorted_numbers = numbers[:]
    steps = []
    comparisons = 0
    moves = 0

    for i in range(1, len(sorted_numbers)):
        key = sorted_numbers[i]
        j = i - 1

        # Move bigger values one place to the right.
        while j >= 0:
            comparisons += 1

            if sorted_numbers[j] > key:
                sorted_numbers[j + 1] = sorted_numbers[j]
                moves += 1
                if record:
                    steps.append({
                        "numbers": sorted_numbers[:],
                        "highlight": [j, j + 1],
                        "message": (
                            f"Compare {sorted_numbers[j]} with key {key}: "
                            f"move {sorted_numbers[j]} right."
                        ),
                        "comparisons": comparisons,
                        "moves": moves,
                    })
                j -= 1
            else:
                if record:
                    steps.append({
                        "numbers": sorted_numbers[:],
                        "highlight": [j, j + 1],
                        "message": (
                            f"Compare {sorted_numbers[j]} with key {key}: "
                            f"{sorted_numbers[j]} <= {key}, stop moving."
                        ),
                        "comparisons": comparisons,
                        "moves": moves,
                    })
                break

        # Put the key in the empty place.
        sorted_numbers[j + 1] = key
        moves += 1
        if record:
            steps.append({
                "numbers": sorted_numbers[:],
                "highlight": [j + 1],
                "message": f"Place key {key} in its correct place.",
                "comparisons": comparisons,
                "moves": moves,
            })

    return sorted_numbers, steps, comparisons, moves


def merge_sort(numbers, record=True):
    """Sort a list with recursive merge sort."""
    work = numbers[:]
    steps = []
    stats = {"comparisons": 0, "moves": 0}

    def merge_part(lo, mid, hi):
        """Merge the two sorted parts work[lo:mid] and work[mid:hi]."""
        left = work[lo:mid]
        right = work[mid:hi]
        i = 0
        j = 0
        k = lo

        while i < len(left) and j < len(right):
            stats["comparisons"] += 1

            if left[i] <= right[j]:
                work[k] = left[i]
                i += 1
            else:
                work[k] = right[j]
                j += 1

            k += 1
            stats["moves"] += 1

        # Copy any values left over from the two halves.
        while i < len(left):
            work[k] = left[i]
            i += 1
            k += 1
            stats["moves"] += 1

        while j < len(right):
            work[k] = right[j]
            j += 1
            k += 1
            stats["moves"] += 1

        if record:
            steps.append({
                "numbers": work[:],
                "highlight": list(range(lo, hi)),
                "message": f"Merge {left} and {right} -> {work[lo:hi]}",
                "comparisons": stats["comparisons"],
                "moves": stats["moves"],
            })

    def sort_part(lo, hi):
        """Sort work[lo:hi] by splitting it in half."""
        if hi - lo <= 1:
            return

        mid = (lo + hi) // 2
        sort_part(lo, mid)
        sort_part(mid, hi)
        merge_part(lo, mid, hi)

    sort_part(0, len(work))
    return work, steps, stats["comparisons"], stats["moves"]


# ---------------------------------------------------------------------------
# Graph algorithms
# ---------------------------------------------------------------------------
def bfs(graph, start, record=True):
    """Visit a graph level by level with a queue."""
    if start not in graph:
        return [], []

    visited = {start}
    queue = deque([start])
    order = []
    steps = []

    while queue:
        node = queue.popleft()
        order.append(node)
        added = []

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                added.append(neighbor)

        if record:
            if added:
                added_text = ", ".join(str(item) for item in added)
                message = f"Visit {node}. Add {added_text} to the queue."
            else:
                message = f"Visit {node}. No new neighbors."

            steps.append({
                "node": node,
                "queue": list(queue),
                "message": message,
            })

    return order, steps


def dfs(graph, start, record=True):
    """Visit a graph by going as deep as possible with recursion."""
    if start not in graph:
        return [], []

    visited = set()
    order = []
    steps = []
    path = []

    def visit(node):
        """Recursive DFS visit."""
        visited.add(node)
        order.append(node)
        path.append(node)

        if record:
            steps.append({
                "node": node,
                "path": path[:],
                "message": f"Visit {node}. Go deeper.",
            })

        for neighbor in graph[node]:
            if neighbor not in visited:
                visit(neighbor)

        # This is the backtracking step.
        path.pop()

    visit(start)
    return order, steps


# ---------------------------------------------------------------------------
# Small tests: run "python3 algorithms.py" to check everything.
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    test_lists = [
        [],
        [1],
        [2, 1],
        [5, 2, 9, 1, 7, 3],
        [3, 3, 1, 2, 3],
        [-4, 0, -10, 5],
    ]

    for numbers in test_lists:
        for sort_function in (bubble_sort, insertion_sort, merge_sort):
            result, steps, comparisons, moves = sort_function(numbers)
            assert result == sorted(numbers)

            if steps:
                assert steps[-1]["numbers"] == sorted(numbers)

            quiet_result, quiet_steps, quiet_comparisons, quiet_moves = (
                sort_function(numbers, record=False)
            )
            assert quiet_result == result
            assert quiet_steps == []
            assert quiet_comparisons == comparisons
            assert quiet_moves == moves

    tree = {
        1: [2, 3],
        2: [1, 4, 5],
        3: [1, 6, 7],
        4: [2],
        5: [2],
        6: [3],
        7: [3],
    }

    bfs_order, bfs_steps = bfs(tree, 1)
    dfs_order, dfs_steps = dfs(tree, 1)

    assert bfs_order == [1, 2, 3, 4, 5, 6, 7]
    assert dfs_order == [1, 2, 4, 5, 3, 6, 7]
    assert len(bfs_steps) == 7
    assert len(dfs_steps) == 7
    assert bfs(tree, 1, record=False) == (bfs_order, [])
    assert dfs(tree, 1, record=False) == (dfs_order, [])

    two_parts = {
        1: [2],
        2: [1],
        3: [4],
        4: [3],
    }

    assert bfs(two_parts, 1)[0] == [1, 2]
    assert dfs(two_parts, 3)[0] == [3, 4]
    assert bfs(two_parts, 99)[0] == []
    assert dfs(two_parts, 99)[0] == []

    print("Bubble Sort:  ", bubble_sort([5, 2, 9, 1, 7, 3])[0])
    print("Insertion Sort:", insertion_sort([5, 2, 9, 1, 7, 3])[0])
    print("Merge Sort:   ", merge_sort([5, 2, 9, 1, 7, 3])[0])
    print("BFS order:    ", bfs_order)
    print("DFS order:    ", dfs_order)
    print("All algorithm tests passed.")
