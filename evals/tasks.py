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
    {
            "task": (
                "Fix range_updates(values, operations). The nonempty integer array supports "
                "('set', left, right, value), ('add', left, right, delta), and ('sum', left, right). "
                "Ranges are zero-based and inclusive. Return a list of sum results. "
                "Updates follow input order. Keep O(log n) per operation."
            ),
            "code": """def range_updates(values, operations):
        n = len(values)
        total = [0] * (4 * n)
        pending_set = [None] * (4 * n)
        pending_add = [0] * (4 * n)
    
        def build(i, left, right):
            if left == right:
                total[i] = values[left]
                return
            mid = (left + right) // 2
            build(2 * i, left, mid)
            build(2 * i + 1, mid + 1, right)
            total[i] = total[2 * i] + total[2 * i + 1]
    
        def apply(i, size, kind, value):
            if kind == 'set':
                total[i] = size * value
                pending_set[i] = value
            else:
                total[i] += size * value
                pending_add[i] += value
    
        def push(i, left, mid, right):
            for child, size in ((2 * i, mid - left + 1), (2 * i + 1, right - mid)):
                if pending_set[i] is not None:
                    apply(child, size, 'set', pending_set[i])
                if pending_add[i]:
                    apply(child, size, 'add', pending_add[i])
            pending_set[i] = None
            pending_add[i] = 0
    
        def visit(i, left, right, start, end, kind, value):
            if end < left or right < start:
                return 0
            if start <= left and right <= end:
                if kind == 'sum':
                    return total[i]
                apply(i, right - left + 1, kind, value)
                return 0
            mid = (left + right) // 2
            push(i, left, mid, right)
            a = visit(2 * i, left, mid, start, end, kind, value)
            b = visit(2 * i + 1, mid + 1, right, start, end, kind, value)
            total[i] = total[2 * i] + total[2 * i + 1]
            return a + b
    
        build(1, 0, n - 1)
        answers = []
        for kind, left, right, *values in operations:
            result = visit(1, 0, n - 1, left, right, kind, values[0] if values else 0)
            if kind == 'sum':
                answers.append(result)
        return answers
    """,
            "hidden": """assert range_updates([1, 2, 3, 4], [
        ('add', 0, 3, 5), ('set', 0, 3, 2), ('sum', 1, 2),
        ('add', 1, 3, -1), ('sum', 0, 3)]) == [4, 5]
    assert range_updates([7, 8, 9, 10], [
        ('add', 0, 1, 2), ('set', 0, 3, 0), ('sum', 0, 0),
        ('add', 0, 3, 3), ('set', 1, 2, -5), ('sum', 0, 3)]) == [0, -4]
    assert range_updates([4], [('set', 0, 0, 0), ('add', 0, 0, -3), ('sum', 0, 0)]) == [-3]
    """,
        },
        {
            "task": (
                "Fix connectivity(n, operations) for nodes 0 through n-1. "
                "('union', a, b) joins two components, ('connected', a, b) appends a bool, "
                "('checkpoint',) saves state, and ('rollback',) restores and removes the "
                "latest checkpoint. Checkpoints can be nested. Each rollback has a "
                "checkpoint. Return the connected answers in order."
            ),
            "code": """def connectivity(n, operations):
        parent = list(range(n))
        size = [1] * n
        history = []
        checkpoints = []
        answers = []
    
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
    
        for kind, *args in operations:
            if kind == 'checkpoint':
                checkpoints.append(len(history))
            elif kind == 'rollback':
                target = checkpoints.pop()
                while len(history) > target:
                    child, root, old_size = history.pop()
                    parent[child] = child
                    size[root] = old_size
            else:
                a, b = map(find, args)
                if kind == 'connected':
                    answers.append(a == b)
                elif a != b:
                    if size[a] < size[b]:
                        a, b = b, a
                    history.append((b, a, size[a]))
                    parent[b] = a
                    size[a] += size[b]
        return answers
    """,
            "hidden": """assert connectivity(4, [
        ('union', 0, 1), ('union', 2, 3), ('checkpoint',), ('union', 0, 2),
        ('connected', 0, 3), ('rollback',), ('connected', 0, 3),
        ('connected', 2, 3)]) == [True, False, True]
    assert connectivity(5, [
        ('checkpoint',), ('union', 0, 1), ('checkpoint',), ('union', 1, 2),
        ('union', 0, 2), ('connected', 0, 2), ('rollback',), ('connected', 1, 2),
        ('connected', 0, 1), ('rollback',), ('connected', 0, 1)]) == [True, False, True, False]
    assert connectivity(1, [('checkpoint',), ('rollback',), ('connected', 0, 0)]) == [True]
    """,
        },
        {
            "task": (
                "Fix match_all(text, patterns), a trie-based multi-pattern matcher. "
                "Patterns are nonempty strings. Return a list of (start_index, pattern_index) "
                "pairs sorted lexicographically. Include overlapping matches and match duplicate "
                "patterns separately by index. Keep the trie and failure-link approach."
            ),
            "code": """from collections import deque
    
    def match_all(text, patterns):
        children, failure, output = [{}], [0], [[]]
        for pid, pattern in enumerate(patterns):
            node = 0
            for char in pattern:
                if char not in children[node]:
                    children[node][char] = len(children)
                    children.append({})
                    failure.append(0)
                    output.append([])
                node = children[node][char]
            output[node] = [pid]
    
        queue = deque(children[0].values())
        while queue:
            node = queue.popleft()
            for char, child in children[node].items():
                queue.append(child)
                fallback = failure[node]
                while fallback and char not in children[fallback]:
                    fallback = failure[fallback]
                failure[child] = children[fallback].get(char, 0)
    
        node = 0
        matches = []
        for index, char in enumerate(text):
            while node and char not in children[node]:
                node = failure[node]
            node = children[node].get(char, 0)
            for pid in output[node]:
                matches.append((index - len(patterns[pid]) + 1, pid))
        return sorted(matches)
    """,
            "hidden": """assert match_all('ushers', ['she', 'he', 'hers']) == [(1, 0), (2, 1), (2, 2)]
    assert match_all('aaa', ['a', 'aa', 'a']) == [
        (0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (2, 2)]
    assert match_all('aabaa', ['aa', 'baa', 'x']) == [(0, 0), (2, 1), (3, 0)]
    assert match_all('', ['a']) == []
    assert match_all('abc', []) == []
    """,
        },
        {
            "task": (
                "Fix schedule_exact(jobs, k). Each job is (start, end, profit), with "
                "start < end and possibly negative profit. Pick exactly k non-overlapping "
                "jobs with maximum total profit. A job may start when another ends. "
                "Return None if impossible and 0 for k == 0. Use O(n log n + nk) time."
            ),
            "code": """from bisect import bisect_left
    
    def schedule_exact(jobs, k):
        jobs = sorted(jobs, key=lambda job: job[1])
        ends = [job[1] for job in jobs]
        dp = [[0] * (k + 1) for _ in range(len(jobs) + 1)]
        for i, (start, end, profit) in enumerate(jobs, 1):
            compatible = bisect_left(ends, start, hi=i - 1)
            for count in range(1, k + 1):
                dp[i][count] = max(dp[i - 1][count], dp[compatible][count - 1] + profit)
        return dp[-1][k]
    """,
            "hidden": """assert schedule_exact([(2, 4, 6), (0, 2, 5), (1, 5, 15)], 2) == 11
    assert schedule_exact([(0, 1, -5), (1, 2, -2), (0, 2, 30)], 2) == -7
    assert schedule_exact([(0, 3, 10), (1, 2, 20)], 2) is None
    assert schedule_exact([(5, 6, -8)], 1) == -8
    assert schedule_exact([], 0) == 0
    assert schedule_exact([], 1) is None
    """,
        },
        {
            "task": (
                "Fix cheapest_route(edges, start, goal, max_edges). Each directed edge "
                "is (source, destination, nonnegative cost). Return the minimum total "
                "cost using at most max_edges edges, None if unreachable within the limit, "
                "and 0 when start equals goal. Nodes are strings and parallel edges are allowed."
            ),
            "code": """from collections import defaultdict
    from heapq import heappush, heappop
    
    def cheapest_route(edges, start, goal, max_edges):
        graph = defaultdict(list)
        for a, b, cost in edges:
            graph[a].append((b, cost))
        best = {start: 0}
        queue = [(0, 0, start)]
        while queue:
            cost, used, node = heappop(queue)
            if cost != best[node]:
                continue
            if node == goal:
                return cost
            if used == max_edges:
                continue
            for destination, weight in graph[node]:
                next_cost = cost + weight
                if next_cost < best.get(destination, float('inf')):
                    best[destination] = next_cost
                    heappush(queue, (next_cost, used + 1, destination))
        return None
    """,
            "hidden": """assert cheapest_route([
        ('s', 'x', 5), ('s', 'a', 0), ('a', 'x', 1), ('x', 't', 1)], 's', 't', 2) == 6
    assert cheapest_route([
        ('s', 'x', 5), ('s', 'a', 0), ('a', 'x', 1), ('x', 't', 1)], 's', 't', 3) == 2
    assert cheapest_route([('s', 'a', 0), ('a', 't', 1)], 's', 't', 1) is None
    assert cheapest_route([('s', 't', 8), ('s', 't', 1), ('t', 's', 0)], 's', 't', 1) == 1
    assert cheapest_route([('s', 't', 0)], 's', 't', 0) is None
    assert cheapest_route([], 's', 's', 0) == 0
    """,
        },
     
]