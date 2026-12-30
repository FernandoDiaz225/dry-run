"""Short lessons for the course units 1 to 12, which were first written as questions only."""
from engine import lesson
from units_a import NODE
from units_b import PRE, draw

BOX = NODE + "\nhead = make([1, 2, 3])"
FIG = draw("1, 2, 3, 4, 5")
ROOT = PRE.replace("@T", "1, 2, 3, 4, 5")


def unit(name, **items):
    for concept, args in items.items():
        text, code, *more = args if isinstance(args, tuple) else (args, None)
        lesson(concept, text, code, unit=name, **(more[0] if more else {}))


unit("Unit 1",
     functions=("A function takes values in and hands one back with return. Without return, you get None. An f-string puts values into text: anything inside { } is worked out first.", 'def tag(name, n):\n    return f"{name}-{n + 1}"\n\nprint(tag("bus", 4))'),
     branches=("if, elif, else is one decision. Python tries each test from the top, takes the first True one and skips the rest. Always check the edges: > leaves the number itself out, >= lets it in.", 'n = 10\nif n > 10:\n    print("big")\nelif n > 5:\n    print("medium")'),
     indexing=("Positions go from 0 to len(items) - 1. Before you use a position that came from outside, check that it exists. That check is called a guard.", 'items = ["a", "b", "c"]\nn = 3\nif n < 0 or n >= len(items):\n    print("no such position")'),
     total=("Set a total to 0, walk over the positions and add each item. Watch three things: where i starts, how much it grows, and where it stops.", "nums = [4, 5, 6]\ni, z = 0, 0\nwhile i < len(nums):\n    z = z + nums[i]\n    i = i + 1\nprint(z)"),
     transform=("To change every item, start with an empty list and append the changed version of each one. append changes the list itself and gives back None, so do not write z = z.append(...).", "z = []\nfor n in [1, 2, 3]:\n    z.append(n * 2)\nprint(z)"),
     keep=("To keep only some items, put an if in front of the append. This pattern is called filter.", "z = []\nfor n in [4, 7, 2, 9]:\n    if n > 5:\n        z.append(n)\nprint(z)"),
     count=("To count, add 1 each time the test is True. Adding the item itself would give a sum, not a count.", "z = 0\nfor n in [3, 4, 7]:\n    if n % 2 == 1:\n        z = z + 1\nprint(z)"),
     numbering=("range(start, stop) begins at start and ends before stop. For numbering that begins at 1, use i + 1, because positions begin at 0.", 'names = ["Ana", "Leo"]\nfor i in range(len(names)):\n    print(f"{i + 1}. {names[i]}")'),
     modulo=("n % k is what is left after dividing n by k. It is 0 when k fits exactly. n % 10 is the last digit, and n // 10 is everything except the last digit.", "print(12 % 5)\nprint(347 % 10)\nprint(347 // 10)"),
     check=("To check that all items pass: return False at the first one that fails, and return True only after the loop. If you return True inside the loop, you looked at only one item.", "def all_even(nums):\n    for n in nums:\n        if n % 2 != 0:\n            return False\n    return True\n\nprint(all_even([2, 4, 5]))"),
     build=("Text can be built like a list: start with an empty string and add pieces. If you put the new piece in front, the text comes out backwards.", 'z = ""\nfor c in "abc":\n    z = c + z\nprint(z)'),
     positions=("Sometimes the answer is where, not what. Then loop over positions with range(len(...)) and append i instead of the item.", "nums = [5, 0, 7, 0]\nz = []\nfor i in range(len(nums)):\n    if nums[i] == 0:\n        z.append(i)\nprint(z)"),
     inplace=("In place means: change the list you were given, and make no new one. You need positions for that: nums[i] = something. Writing n = something inside a for loop does not change the list.", "nums = [1, 2, 3]\nfor i in range(len(nums)):\n    nums[i] = nums[i] * 10\nprint(nums)"),
     twoplaces=("You can look at two places in one lap, such as an item and the one after it. Then stop one lap earlier, or i + 1 runs past the end.", "nums = [1, 4, 6]\nfor i in range(len(nums) - 1):\n    print(nums[i], nums[i + 1])"))

unit("Unit 2",
     setting=("d[key] = value adds a pair or replaces the old value. The keys keep the order in which they were first added.", 'd = {"a": 1}\nd["b"] = 2\nd["a"] = 5\nprint(d)'),
     getting=("d[key] crashes with KeyError when the key is missing. d.get(key) gives None instead, and d.get(key, 0) gives 0. None of these adds the key.", 'd = {"a": 1}\nprint(d.get("z"), d.get("z", 0))\nprint(d)'),
     frequency=("The most used dictionary pattern: count how often each thing shows up. Take the count so far, or 0 for a new one, and add 1.", 'd = {}\nfor c in "noon":\n    d[c] = d.get(c, 0) + 1\nprint(d)'),
     looping=("for k in d gives keys. d.values() gives the values, and d.items() gives both at once.", 'd = {"a": 3, "b": 5}\nfor k, v in d.items():\n    print(k, v)'),
     sets=("A set holds each value once and answers \"is it in there?\" in O(1). a & b is what they share, a | b is everything, a - b is what only a has.", "a, b = {1, 2, 3}, {2, 3, 4}\nprint(a & b)\nprint(a - b)"),
     nested=("Lists and dictionaries can sit inside each other. Read from left to right, one bracket at a time, and ask what you are holding after each step.", 'd = {"ana": [90, 70]}\nprint(d["ana"])\nprint(d["ana"][1])'),
     loops=("The inner loop runs completely for every lap of the outer one. Start the inner one at i + 1 to look at each pair once.", 'a = ["x", "y", "z"]\nfor i in range(3):\n    for j in range(i + 1, 3):\n        print(a[i], a[j])'),
     best=("Keep the best so far, start it with a real item, and replace it when something beats it. Starting at 0 goes wrong when every number is negative.", "nums = [-5, -2, -9]\nbest = nums[0]\nfor n in nums:\n    if n > best:\n        best = n\nprint(best)"))

unit("Unit 3",
     stack=("Last in, first out. append puts on top, pop() takes the top off, and s[-1] looks at the top without taking it.", "s = [1, 2]\ns.append(3)\nprint(s[-1])\ns.pop()\nprint(s)"),
     brackets=("Put each opening bracket on a stack. A closing one must match the one on top, which you then take off. In the end the stack must be empty.", 's = []\nfor c in "(()":\n    if c == "(":\n        s.append(c)\n    elif s:\n        s.pop()\nprint(len(s))  # 1 left open'),
     queue=("First in, first out. Use deque: append at the back and popleft at the front, both O(1). pop(0) on a list is O(n), because everyone moves over.", "from collections import deque\nq = deque([1, 2])\nq.append(3)\nprint(q.popleft(), list(q))"),
     opposite=("One position at each end, moving toward the middle. In a sorted list: is the sum too small? Move left up. Too big? Move right down.", "a, l, r = [1, 4, 6, 9], 0, 3\nwhile a[l] + a[r] != 10:\n    if a[l] + a[r] < 10:\n        l += 1\n    else:\n        r -= 1\nprint(a[l], a[r])"),
     same=("Both positions go the same way. The fast one reads each item. The slow one marks where the next kept item goes. It works in place, with O(1) extra memory.", "a, slow = [0, 3, 0, 5], 0\nfor n in a:\n    if n != 0:\n        a[slow] = n\n        slow += 1\nprint(a[:slow])"),
     swap=("a, b = b, a swaps, because the whole right side is worked out first. A star takes everything that is left: first, *rest = nums.", "a, b = 1, 2\na, b = b, a\nprint(a, b)\nfirst, *rest = [7, 8, 9]\nprint(rest)"),
     choose="Newest first, or matching pairs: stack. Oldest first: queue. Sorted list, or comparing both ends: two pointers. \"Did I see this before?\": set. \"How many of each?\": dictionary.")

unit("Unit 4",
     single=("One loop over n items is O(n). A loop that always runs 5 times is O(1), whatever the size of the data. Ask: do the laps grow with n?", "nums = [3, 1, 4]\nlaps = 0\nfor n in nums:\n    laps += 1\nprint(laps)  # as many as there are items"),
     sequence=("Loops one after another add up: n + n is 2n, and that is still O(n). Only loops inside each other multiply.", "n, steps = 100, 0\nfor i in range(n):\n    steps += 1\nfor i in range(n):\n    steps += 1\nprint(steps)"),
     nestedo=("A loop over n inside a loop over n is O(n²). If the inner loop gets shorter each time, it is about half of that, and still O(n²), because fixed factors are dropped.", "n, steps = 10, 0\nfor i in range(n):\n    for j in range(i, n):\n        steps += 1\nprint(steps)  # about half of 100"),
     halving=("When the amount left is cut in half every lap, it is O(log n). Doubling a counter until it reaches n is the same thing.", "i, steps = 1, 0\nwhile i < 1000:\n    i = i * 2\n    steps += 1\nprint(steps)"),
     builtins="Hidden loops. O(n): x in list, sum, max, count, slices, insert(0, x), pop(0). O(1): append, pop(), len, and x in a set or dictionary. O(n log n): sort and sorted.",
     space="Count only what you make. A few variables: O(1). A new list, set or dictionary with one entry for each item: O(n). Recursion that goes n deep: O(n), for the waiting calls.",
     simplify="Drop fixed numbers and keep the biggest part: 3n² + 5n + 2 is O(n²). Two different inputs stay separate: O(a + b), or O(a × b) when one loop is inside the other. Order: 1, log n, n, n log n, n², 2ⁿ.")

unit("Unit 5",
     init=("__init__ runs by itself when you make an object. It saves the starting values on self. A value like fill=0 is used when you leave it out.", "class Cup:\n    def __init__(self, size, fill=0):\n        self.size = size\n        self.fill = fill\n\nc = Cup(8)\nprint(c.size, c.fill)"),
     methods=("A method is a function in a class. self is the object before the dot. It reads and changes that object's own data.", "class Jar:\n    def __init__(self):\n        self.n = 0\n\n    def add(self, x):\n        self.n += x\n\nj = Jar()\nj.add(5)\nprint(j.n)"),
     refs=("b = a gives one object two names. Changing the object shows up under both. Giving b a new object only moves b.", "a = Node(1)\nb = a\nb.val = 7\nprint(a.val)", {"pre": NODE}),
     links=("Each node has a val and a next. a.next = b links them. Reading a.next.next.val means: two hops, then the value.", "a, b = Node(1), Node(2)\na.next = b\nprint(a.next.val)\nprint(b.next)", {"pre": NODE}),
     walk=("Start with cur = head. while cur: use cur.val, then cur = cur.next. If you need to stop on the last node, use while cur.next instead.", "cur = head\nwhile cur.next:\n    cur = cur.next\nprint(cur.val)", {"pre": BOX}),
     building=("To add at the front: make a node that points to the old head, and call it head. To add at the back, keep a second name that stays on the last node.", "head = None\nfor n in [1, 2, 3]:\n    head = Node(n, head)\nprint(vals(head))", {"pre": NODE}),
     empty=("Ask three questions about every linked list function. What if the head is None? What if there is only one node? And does the head change? If it does, return the new head.", "head = None\nif head is None:\n    print(\"nothing to do\")"))

unit("Unit 6",
     stop=("break leaves the loop at once. a = b = 0 gives both names the same value. With objects, both names then point to the same object.", "slow = fast = head\nfast = fast.next\nprint(slow.val, fast.val)", {"pre": BOX}),
     passes=("You may walk the list more than once. First pass: count the nodes. Second pass: walk to the place you want. Two passes are still O(n).", "n, cur = 0, head\nwhile cur:\n    n, cur = n + 1, cur.next\ncur = head\nfor _ in range(n - 1):\n    cur = cur.next\nprint(cur.val)  # the last one", {"pre": BOX}),
     temp=("Put a helper node in front of the head. Then the head is a normal node with something before it, and needs no special case. In the end, return temp.next.", "temp = Node(0, head)\ntemp.next = temp.next.next  # drop the first\nprint(vals(temp.next))", {"pre": BOX}),
     delete=("To remove a node, stand on the one before it: prev.next = prev.next.next. That is why you often carry two names, prev and cur.", "prev, cur = head, head.next\nprev.next = cur.next\nprint(vals(head))", {"pre": BOX}),
     middle=("slow moves one step and fast moves two. When fast reaches the end, slow is in the middle. One pass, and no counting.", "slow = fast = head\nwhile fast and fast.next:\n    slow = slow.next\n    fast = fast.next.next\nprint(slow.val)", {"pre": BOX}),
     cycle=("If the chain loops back on itself, a fast walker catches up with a slow one, like on a running track. If fast reaches None, there is no loop.", "head.next.next.next = head  # make a loop\nslow = fast = head\nwhile fast and fast.next:\n    slow, fast = slow.next, fast.next.next\n    if slow is fast:\n        print(\"loop\")\n        break", {"pre": BOX}),
     reverse=("Three moves for each node: save the next one, turn the arrow back, step forward. In the end, prev is the new head.", "prev, cur = None, head\nwhile cur:\n    nxt = cur.next   # save\n    cur.next = prev  # turn\n    prev, cur = cur, nxt\nprint(vals(prev))", {"pre": BOX}))

unit("Unit 7",
     base=("The base case is the smallest input, answered without another call. Make sure every path reaches it. n <= 0 is safer than n == 0, in case you jump past it.", "def f(n):\n    if n <= 0:\n        return 0\n    return 1 + f(n - 2)\n\nprint(f(5))"),
     trace=("Write each call as a line, and replace the inner call with its answer once you know it. Go down to the base case, then back up.", "def f(n):\n    if n == 0:\n        return 0\n    return n + f(n - 1)\n\nprint(f(3))  # 3 + (2 + (1 + 0))"),
     unwind=("Code before the recursive call runs on the way down. Code after it runs on the way back up, in reverse order.", "def f(n):\n    if n == 0:\n        return\n    print(\"down\", n)\n    f(n - 1)\n    print(\"up\", n)\n\nf(2)"),
     lists=("Handle the first item, and let the call handle nums[1:], the rest. The empty list is the base case. Each slice makes a copy, so it costs O(n) each time.", "def total(nums):\n    if not nums:\n        return 0\n    return nums[0] + total(nums[1:])\n\nprint(total([4, 5, 6]))"),
     helper=("When the recursion needs extra things, like a position or a result so far, put it in a helper with more parameters. The main function only starts it.", "def total(nums):\n    def go(i):\n        if i == len(nums):\n            return 0\n        return nums[i] + go(i + 1)\n    return go(0)\n\nprint(total([4, 5, 6]))"),
     search=("In a sorted list, look in the middle. Too small? Drop the left half. Too big? Drop the right half. O(log n). Move past the middle with mid + 1 or mid - 1.", "a, x = [2, 5, 8, 11], 8\nl, r = 0, 3\nwhile l <= r:\n    m = (l + r) // 2\n    if a[m] == x:\n        print(\"at\", m)\n        break\n    if a[m] < x:\n        l = m + 1\n    else:\n        r = m - 1"),
     cost="Time: how many calls there are, times the work in each. One call per step is O(n). Two calls per step can be O(2ⁿ). Halving is O(log n). Space: how many calls are waiting at once.")

unit("Unit 8",
     words=("Root: the top. Leaf: no children. Siblings: same parent. Height: the longest way down. Balanced: both sides are about equally tall. Binary search tree: smaller on the left, bigger on the right.", None, {"figure": FIG}),
     preorder=("Node, left, right. You write a node down when you arrive. The root comes first. Here: 1, 2, 4, 5, 3.", None, {"figure": FIG}),
     inorder=("Left, node, right. Go left as far as you can before you write anything. In a binary search tree, this gives sorted order. Here: 4, 2, 5, 1, 3.", None, {"figure": FIG}),
     postorder=("Left, right, node. A node is written only when both of its sides are done. The root comes last. Here: 4, 5, 2, 3, 1.", None, {"figure": FIG}),
     levels=("Use a queue. Take a node from the front, add its children at the back, repeat. That visits row by row.", "from collections import deque\nq, z = deque([root]), []\nwhile q:\n    node = q.popleft()\n    z.append(node.val)\n    for kid in (node.left, node.right):\n        if kid:\n            q.append(kid)\nprint(z)", {"pre": ROOT, "figure": FIG}),
     height=("Ask both sides for their answer, then combine them. Count: 1 + left + right. Number of levels: 1 + the bigger of the two. An empty tree gives 0.", "def levels(node):\n    if node is None:\n        return 0\n    a = levels(node.left)\n    b = levels(node.right)\n    return 1 + max(a, b)\n\nprint(levels(root))", {"pre": ROOT, "figure": FIG}),
     pick="Copy a tree, or handle parents first: preorder. Sorted order from a search tree: inorder. Children before parents, like deleting or measuring height: postorder. Rows, or the closest one: level by level.")

unit("Unit 9",
     order=("Breadth first search reads the tree like a page: row by row, from left to right. Here: 1, 2, 3, 4, 5.", None, {"figure": FIG}),
     queue=("The queue holds nodes that were found but not handled yet. After you handle 1, it holds 2 and 3. After 2, it holds 3, 4, 5.", None, {"figure": FIG}),
     write="Always the same shape. If there is no root, return early. Put the root in a deque. While the queue is not empty: popleft, use the node, append the left child, append the right child.",
     rows=("To handle one row at a time, read len(q) when the row starts and loop exactly that many times. Read it once, because the queue grows while you add children.", "from collections import deque\nq = deque([root])\nwhile q:\n    row = []\n    for _ in range(len(q)):\n        n = q.popleft()\n        row.append(n.val)\n        for k in (n.left, n.right):\n            if k:\n                q.append(k)\n    print(row)", {"pre": ROOT}),
     perlevel="Set up the answer for a row before its inner loop, update it for each node, and save it after. That gives the sum, the biggest value or the count for each level.",
     side="From the right side you see the last node of each row, and from the left side the first one. Zigzag: read every second row backwards.",
     early="BFS reaches close nodes first. For the closest leaf or the shortest way, you can stop as soon as you find one. DFS might find a deeper one first.",
     choose="Closest, shortest, or per level: BFS. Whole paths, heights or subtrees: DFS. Both visit every node once, so the time is the same.",
     cost="Time O(n): each node goes in and out of the queue once. Space is the widest row. In a full tree, the last row holds about half of all nodes, so it is O(n). DFS needs memory only for the height.")

GRAPH = 'g = {"A": ["B", "C"], "B": ["D"],\n     "C": ["D"], "D": []}\n'
unit("Unit 10",
     vocab="Node: a thing. Edge: a connection. Directed: one way. Weighted: each edge has a cost. Degree: how many edges a node has. Cycle: a way back to where you started. Connected: everyone can reach everyone.",
     lists=("An edge list says who is connected: pairs. An adjacency list groups them: for each node, its neighbors. For edges that go both ways, add both directions.", 'g = {}\nfor a, b in [("A", "B"), ("A", "C")]:\n    g.setdefault(a, []).append(b)\n    g.setdefault(b, []).append(a)\nprint(g)'),
     matrix=("A table with one row and one column for each node. m[a][b] is 1 when there is an edge. Checking one edge is O(1), but it always takes n × n memory.", "m = [[0, 1, 0],\n     [1, 0, 1],\n     [0, 1, 0]]\nprint(m[0][1], m[0][2])"),
     bfs=("Like on a tree, plus a seen set. Mark a node when you put it in the queue, not when you take it out. Otherwise it can get in twice.", "from collections import deque\n" + GRAPH + 'q, seen = deque(["A"]), {"A"}\nwhile q:\n    x = q.popleft()\n    print(x)\n    for y in g[x]:\n        if y not in seen:\n            seen.add(y)\n            q.append(y)'),
     dfs=("Go to a neighbor, then to its neighbor, as deep as you can, and come back when you are stuck. Recursion does the coming back for you.", GRAPH + 'def go(x, seen):\n    seen.append(x)\n    for y in g[x]:\n        if y not in seen:\n            go(y, seen)\n    return seen\n\nprint(go("A", []))'),
     visited="The seen set keeps you from walking in circles. To count separate groups: go over all nodes, and each time you find one that was not seen, start a search and add 1.",
     paths="With no weights, BFS gives the shortest path, because it reaches everything 1 step away before anything 2 steps away. Both searches cost O(nodes + edges).")

unit("Unit 11",
     grid=("Each cell is a node, and its neighbors are up, down, left and right. Always check that r and c are inside before you read the cell.", "g = [[1, 0], [1, 1]]\nr, c = 0, 0\nfor dr, dc in [(1, 0), (0, 1)]:\n    a, b = r + dr, c + dc\n    if 0 <= a < 2 and 0 <= b < 2:\n        print(a, b, g[a][b])"),
     fill=("Start on one cell, mark it, and do the same with every matching neighbor. To count islands: go over all cells, and for each new piece of land, add 1 and fill the whole island.", "g = [[1, 1, 0], [0, 0, 1]]\n\ndef fill(r, c):\n    inside = 0 <= r < 2 and 0 <= c < 3\n    if inside and g[r][c] == 1:\n        g[r][c] = 0\n        fill(r + 1, c)\n        fill(r - 1, c)\n        fill(r, c + 1)\n        fill(r, c - 1)\n\nfill(0, 0)\nprint(g)"),
     backtrack=("Choose, go on, undo. At each step try every option, and take it back before the next one. Save a copy of the path, because the path itself keeps changing.", "z, path = [], []\n\ndef go(i):\n    if i == 2:\n        z.append(path[:])  # a copy\n        return\n    for x in \"ab\":\n        path.append(x)\n        go(i + 1)\n        path.pop()\n\ngo(0)\nprint(len(z))".replace("    if i == 2:\n        z.append(path[:])  # a copy\n        return\n", "    if i == 2:\n        return z.append(path[:])\n")),
     topo="For tasks that depend on each other, like courses. Take the ones that wait for nothing, cross them off, and see who is free now. If some are left over, they wait for each other in a circle, and no order exists.",
     heap=("A heap gives you the smallest item first. Push and pop are O(log n). For the biggest first, push negative numbers. For the k biggest, keep a heap of size k.", "import heapq\nh = []\nfor n in [5, 1, 8]:\n    heapq.heappush(h, -n)\nprint(-heapq.heappop(h))  # the biggest"),
     dijkstra="Shortest path when edges have costs. Always go on from the closest node so far, using a heap. If you find a cheaper way to a neighbor, write it down. It does not work with negative costs.",
     union=("It keeps track of groups. Each node points to a parent, and the one at the top names the group. Same top means same group. To join two groups, point one top to the other.", "parent = [0, 0, 1, 3]\n\ndef find(x):\n    while parent[x] != x:\n        x = parent[x]\n    return x\n\nprint(find(2), find(3))"))

unit("Unit 12",
     idea="Dynamic programming is recursion that remembers. It fits when a problem is built from smaller versions of itself, and the same small ones come up again and again.",
     memo=("Look in the notebook first. If the answer is there, return it. If not, work it out, save it and return it. fib goes from O(2ⁿ) to O(n).", "memo = {}\n\ndef fib(n):\n    if n < 2:\n        return n\n    if n not in memo:\n        memo[n] = fib(n - 1) + fib(n - 2)\n    return memo[n]\n\nprint(fib(30))"),
     table=("Fill a list from the smallest case up. Position i holds the answer for i. When each step needs only the last two, two variables are enough: O(1) memory.", "a, b = 0, 1\nfor _ in range(7):\n    a, b = b, a + b\nprint(a)"),
     recurrence="Say in words what t[i] means. Then ask: what was the last step? Each possible last step points to a smaller answer. Add them for \"how many ways\", take the best for \"how much at most\".",
     pickskip=("At each item, take it or skip it. If taking it blocks the one next to it: best[i] = max(best[i - 1], nums[i] + best[i - 2]).", "best = [2, 7]\nbest.append(max(best[1], 9 + best[0]))\nprint(best)"),
     grids=("Two things change, so the table has two directions. Cell (r, c) is built from the one above, the one on the left, or both. Fill the first row and column first.", "t = [[1, 1, 1], [1, 0, 0]]\nfor c in range(1, 3):\n    t[1][c] = t[0][c] + t[1][c - 1]\nprint(t)"),
     knapsack=("Items have a weight and a value, and the bag has a limit. For every limit, keep the best value. If each item can be used once, go through the limits from high to low.", "best = [0] * 5\nfor w, v in [(2, 3), (3, 4)]:\n    for cap in range(4, w - 1, -1):\n        best[cap] = max(best[cap], best[cap - w] + v)\nprint(best)".replace("best[cap] = max(best[cap], best[cap - w] + v)", "new = best[cap - w] + v\n        best[cap] = max(best[cap], new)")))
