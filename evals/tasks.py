TASKS = [
    {"task": "Write total(cart): 10% off if sum is 100 or more",
     "code": "def total(c):\n    s = sum(c)\n    return s*0.9 if s > 100 else s",
     "hidden": "assert total([100]) == 90\nassert total([50]) == 50"},
    {"task": "Write binpow(a, b) returning a to the power b",
     "code": "def binpow(a, b):\n    r = 1\n    while b > 1:\n        if b & 1: r *= a\n        a *= a\n        b >>= 1\n    return r",
     "hidden": "assert binpow(2, 10) == 1024\nassert binpow(5, 0) == 1"},
     {
        "task": (
            "Fix merge_intervals(intervals). Return sorted (start, end) tuples "
            "merging overlapping or endpoint-touching closed intervals. "
            "Return [] for empty input."
        ),
        "code": """def merge_intervals(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start < merged[-1][1]:
            merged[-1] = (merged[-1][0], end)
        else:
            merged.append((start, end))
    return merged
""",
        "hidden": """assert merge_intervals([(1, 10), (2, 3), (8, 12), (12, 13)]) == [(1, 13)]
assert merge_intervals([(8, 9), (2, 4), (4, 6)]) == [(2, 6), (8, 9)]
assert merge_intervals([(3, 3), (3, 3)]) == [(3, 3)]
assert merge_intervals([]) == []
""",
    },
     {
        "task": (
            "Fix lru(capacity, operations). The operations are ('put', key, value) "
            "and ('get', key). Return one value per get, or -1 for a miss. "
            "Successful gets and puts refresh recency. Evict the least recently "
            "used key when full. Capacity may be zero."
        ),
        "code": """from collections import OrderedDict

def lru(capacity, operations):
    cache = OrderedDict()
    output = []
    for action, key, *values in operations:
        if action == 'get':
            output.append(cache.get(key, -1))
        else:
            if len(cache) >= capacity:
                cache.popitem(last=False)
            cache[key] = values[0]
    return output
""",
        "hidden": """assert lru(2, [('put', 'a', 1), ('put', 'b', 2), ('get', 'a'), ('put', 'c', 3), ('get', 'b'), ('get', 'a')]) == [1, -1, 1]
assert lru(2, [('put', 'a', 1), ('put', 'b', 2), ('put', 'b', 9), ('get', 'a'), ('get', 'b')]) == [1, 9]
assert lru(0, [('put', 'a', 1), ('get', 'a')]) == [-1]
assert lru(1, [('get', 'missing'), ('put', 'x', 0), ('get', 'x')]) == [-1, 0]
""",
    },
    {
        "task": (
            "Fix shortest_distance(edges, start, goal). Edges are directed "
            "(source, destination, nonnegative weight) triples. Return the minimum "
            "total weight, None if unreachable, and 0 when start equals goal."
        ),
        "code": """from collections import defaultdict, deque

def shortest_distance(edges, start, goal):
    graph = defaultdict(list)
    for source, destination, weight in edges:
        graph[source].append((destination, weight))
    queue = deque([(start, 0)])
    seen = {start}
    while queue:
        node, cost = queue.popleft()
        if node == goal:
            return cost
        for neighbor, weight in graph[node]:
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append((neighbor, cost + weight))
    return None
""",
        "hidden": """assert shortest_distance([('a', 'c', 10), ('a', 'b', 2), ('b', 'c', 1)], 'a', 'c') == 3
assert shortest_distance([('a', 'b', 8), ('a', 'b', 0), ('b', 'c', 2), ('c', 'b', 0)], 'a', 'c') == 2
assert shortest_distance([('a', 'b', 1)], 'b', 'a') is None
assert shortest_distance([], 'a', 'a') == 0
""",
    },
     {
        "task": (
            "Fix build_order(tasks, dependencies). Tasks are distinct strings. "
            "Each dependency is (prerequisite, dependent). Return the "
            "lexicographically smallest valid ordering of all tasks, or None "
            "if the graph contains any cycle."
        ),
        "code": """from collections import deque

def build_order(tasks, dependencies):
    outgoing = {task: [] for task in tasks}
    incoming = dict.fromkeys(tasks, 0)
    for first, second in dependencies:
        outgoing[first].append(second)
        incoming[second] += 1
    ready = deque(sorted(task for task in tasks if incoming[task] == 0))
    order = []
    while ready:
        task = ready.popleft()
        order.append(task)
        for neighbor in outgoing[task]:
            incoming[neighbor] -= 1
            if incoming[neighbor] == 0:
                ready.append(neighbor)
    return order
""",
        "hidden": """assert build_order(['c', 'b', 'a'], [('a', 'b')]) == ['a', 'b', 'c']
assert build_order(['a', 'b', 'c'], [('b', 'c'), ('c', 'b')]) is None
assert build_order(['b', 'a'], [('a', 'a')]) is None
assert build_order(['z', 'a'], []) == ['a', 'z']
assert build_order([], []) == []
""",
    },
     {
        "task": (
            "Fix longest_window(values, k). Return the length of the longest "
            "contiguous window containing at most k distinct integers. Return "
            "0 for an empty list or k <= 0. Aim for linear time."
        ),
        "code": """from collections import Counter

def longest_window(values, k):
    counts = Counter()
    left = best = 0
    for right, value in enumerate(values):
        counts[value] += 1
        if len(counts) > k:
            del counts[values[left]]
            left += 1
        best = max(best, right - left + 1)
    return best
""",
        "hidden": """assert longest_window([1, 1, 2, 3], 2) == 3
assert longest_window([1, 2, 1, 3, 4, 3, 3], 2) == 4
assert longest_window([8, 8, 8, 8], 1) == 4
assert longest_window([8, 8, 8, 8], 0) == 0
assert longest_window([], 3) == 0
""",
    },
     
]