"""Units 7 to 12. Original questions on the same concepts as the course."""
from engine import bug, level, mc, order, out

V = lambda key, *values: tuple({key: v} for v in values)  # noqa: E731

# ---------------------------------------------------------------- Unit 7
level("Recursion and binary search", "Unit 7", base="Base cases", trace="Tracing the returns", unwind="Before and after the call", lists="Recursion on lists",
      helper="Helper functions", search="Binary search", cost="What recursion costs")

bug("base", 1, "This should return n × (n - 1) × ... × 1.", """
def fact(n):
    if n <= 1:
        return 1
    z = n * fact(n - 1)
    return z
""", "    if n <= 1:", "    if n == 1:", ("fact(0)", "1"), "Try the smallest inputs. Do they all stop?", "fact(0) calls fact(-1), then fact(-2), and never lands on exactly 1. n <= 1 catches it.")
mc("base", 2, "def f(n): if n == 0, return 0. Otherwise return 1 + f(n - 2). What happens with f(5)?", "It jumps past 0 and never stops", ["It stops at 0 and returns 2", "It stops at 0 and returns 3", "It returns 5"], "Write down n for each call: 5, 3, ...",
   "n goes 5, 3, 1, -1, -3 and so on. It never equals 0, so Python stops it with RecursionError. n <= 0 would be safe.")

out("trace", 1, """
def f(n):
    if n <= 0:
        return 0
    return n + f(n - 2)

print(f(@A))
""", "Write it as a sum: n + (n - 2) + ...", "Each call adds its own n and passes on n - 2. The sum stops at 0 or below.", V("A", "7", "6", "5"), slips=[("n - 2)", "n - 1)"), ("n + f", "1 + f"), ("return 0", "return 1")])
out("trace", 2, """
def f(a, b):
    if b == 0:
        return a
    return f(b, a % b)

print(f(@A, @B))
""", "Write the pair (a, b) for each call.", "Each call becomes (b, a % b) until b is 0. This finds the largest number that divides both.", ({"A": 12, "B": 8}, {"A": 21, "B": 14}, {"A": 9, "B": 4}), slips=[("return a\n", "return b\n"), ("a % b)", "a // b)")], wrong=["2", "3", "1"])

out("unwind", 2, """
z = []
def f(n):
    if n == 0:
        return
    z.append(n)
    f(n - 1)
    z.append(n)

f(@A)
print(z)
""", "The second append waits. For what?", "The first append happens on the way down. The second one waits until the inner call is finished, so it runs on the way back up.", V("A", "3", "2"), slips=[("    f(n - 1)\n    z.append(n)", "    z.append(n)\n    f(n - 1)"), ("    f(n - 1)\n    z.append(n)", "    f(n - 1)"), ("    z.append(n)\n    f(n - 1)\n", "    f(n - 1)\n")])
out("unwind", 2, """
def f(s):
    if s == "":
        return ""
    return f(s[1:]) + s[0]

print(f("@A"))
""", "Where does the first letter end up?", "Each call puts its first letter after everything else, so the word comes out reversed.", V("A", "tree", "node", "abcd"), slips=[("f(s[1:]) + s[0]", "s[0] + f(s[1:])"), ("f(s[1:]) + s[0]", "s[-1] + s[0]")])

out("lists", 2, """
def f(nums):
    if len(nums) == 0:
        return 0
    rest = f(nums[1:])
    if nums[0] > 5:
        return 1 + rest
    return rest

print(f([@A]))
""", "Each call handles one item and trusts the call for the rest.", "It adds 1 for each number above 5 and 0 for the others. 5 itself is not above 5.", V("A", "7, 2, 9, 5", "5, 5, 6", "8, 8, 1, 6"), slips=[("> 5", ">= 5"), ("1 + rest", "nums[0] + rest"), ("    return rest\n", "    return 0\n")])
bug("lists", 2, "This should add up a list using recursion.", """
def total(nums):
    if len(nums) == 0:
        return 0
    z = nums[0] + total(nums[1:])
    return z
""", "total(nums[1:])", "total(nums)", ("total([4, 1, 2])", "7"), "Is the problem getting smaller?", "Passing the same list means it never gets empty, so it never stops. nums[1:] leaves out the item you already used.")

order("lists", 1, "total(nums) should add up a list using recursion.", """
def total(nums):
    if len(nums) == 0:
        return 0
    rest = total(nums[1:])
    return nums[0] + rest
""", ["total([4, 1, 2])", "total([])"], "What has to be checked before the function calls itself?", "The base case comes first, or it never stops. Then the call handles the rest, and this call adds its own number.")

out("helper", 2, """
def odds(nums):
    return go(nums, 0, [])

def go(nums, i, z):
    if i == len(nums):
        return z
    if nums[i] % 2 == 1:
        z.append(nums[i])
    return go(nums, i + 1, z)

print(odds([@A]))
""", "What travels along from one call to the next?", "The helper carries the position and the result list. odds only sets up the starting values.", V("A", "3, 8, 5, 6", "1, 1, 2", "4, 7, 9"), slips=[("nums[i] % 2 == 1", "nums[i] % 2 == 0"), ("append(nums[i])", "append(i)"), ("nums, 0, []", "nums, 1, []")])
mc("helper", 2, "Why not create the result list inside the recursive function itself?", "Each call would start again with an empty list", ["Lists cannot be used in recursive functions", "The results would come out sorted", "Python would turn it into a loop"], "How many times does the first line of a recursive function run?",
   "The body runs again in every call. A driver function makes the list once and passes it to a helper.")

BS = """
def find(nums, x):
    low = 0
    high = len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == x:
            return mid
        elif nums[mid] < x:
            low = mid + 1
        else:
            high = mid - 1
    return -1
"""
out("search", 2, """
nums = [2, 5, 8, 12, 16, 23, 38]
low = 0
high = len(nums) - 1
seen = []
while low <= high:
    mid = (low + high) // 2
    seen.append(nums[mid])
    if nums[mid] == @X:
        break
    elif nums[mid] < @X:
        low = mid + 1
    else:
        high = mid - 1
print(seen)
""", "Start in the middle: position 3.", "Each look throws away half of what is left, so 7 items never need more than 3 looks.", V("X", "23", "8", "3"), slips=[("nums[mid] < @X", "nums[mid] > @X"), ("seen.append(nums[mid])", "seen.append(mid)")], wrong=["[2, 5, 8]", "[12]", "[12, 16, 23]", "[12, 5]"], watch="low high")
bug("search", 2, "This should return the position of x in a sorted list, or -1.", BS, "            low = mid + 1", "            low = mid", ("find([1, 3, 5], 5)", "2"), "What if low and mid are the same?", "mid was already checked, so it must be left out. With low = mid, the range can stop shrinking and the loop never ends.")
order("search", 3, "find(nums, x) should return the position of x in a sorted list, or -1.", """
def find(nums, x):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == x:
            return mid
        elif nums[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
""", ["find([1, 3, 5, 7], 7)", "find([1, 3, 5, 7], 1)", "find([1, 3, 5, 7], 4)", "find([], 2)"], "If the middle is too small, which half can you throw away?", "Check the middle. Too small means the answer can only be on the right, so lo moves past mid. Too big moves hi. Only an empty range means -1.", keep=4)
mc("search", 1, "What must be true about a list before you can use binary search?", "It is sorted", ["It has no repeats", "Its length is a power of 2", "It only has positive numbers"], "How does it know which half to throw away?", "One look at the middle only tells you where to go if smaller items are on the left and bigger ones on the right.")

out("cost", 2, """
calls = 0
def fib(n):
    global calls
    calls = calls + 1
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

fib(@A)
print(calls)
""", "Draw the tree of calls and count every box.", "Each call makes two more, and the same values are worked out again and again. That is why it grows like O(2ⁿ).", V("A", "3", "4", "5"), wrong=["3", "5", "8", "9", "15"], slips=[("print(calls)", "print(fib(@A))")])
mc("cost", 2, "total(nums) calls itself once per item, n calls deep. How much memory do the waiting calls use?", "O(n)", ["O(1)", "O(log n)", "O(n²)"], "How many calls are waiting at the deepest point?", "Every call waits on the call stack until the one inside it returns. That is n calls at the same time.")
mc("cost", 1, "You double the size of a sorted list. How many more looks does binary search need at most?", "1 more", ["Twice as many", "10 more", "The same number"], "What does the first look do to the bigger list?", "One look cuts the doubled list back to its old size. That is what O(log n) means.")
mc("cost", 2, "Merge sort splits the list in half until the pieces have one item, then merges them. What is the time?", "O(n log n)", ["O(n)", "O(log n)", "O(n²)"], "How many levels of splitting are there, and how much work is each level?", "There are log n levels, and merging takes n steps on each level.")

# ---------------------------------------------------------------- Unit 8
TREE = """
class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def grow(v, i=0):
    if i >= len(v) or v[i] is None:
        return None
    return Node(v[i], grow(v, 2 * i + 1), grow(v, 2 * i + 2))
"""


def draw(T, **_):
    """Draws a tree given level by level, up to three levels."""
    v = eval(f"[{T}]") + [None] * 7  # noqa: S307
    s = [" " if x is None else str(x) for x in v]
    rows = [f"      {s[0]}"]
    if s[1] + s[2] != "  ":
        rows += [f"    {'/' if s[1] != ' ' else ' '}   {'\\' if s[2] != ' ' else ' '}", f"   {s[1]}     {s[2]}"]
    if "".join(s[3:7]).strip():
        rows += [f"  {'/' if s[3] != ' ' else ' '} {'\\' if s[4] != ' ' else ' '}   {'/' if s[5] != ' ' else ' '} {'\\' if s[6] != ' ' else ' '}", f" {s[3]}   {s[4]} {s[5]}   {s[6]}"]
    return "\n".join(r.rstrip() for r in rows)


TREES = V("T", "1, 2, 3, 4, 5", "5, 3, 8, 1, 4, 7, 9", "6, 2, 7, None, 4, None, 9")
PRE = TREE + "\nroot = grow([@T])"
WALK = """
z = []
def walk(node):
    if node is None:
        return
    z.append(node.val)
    walk(node.left)
    walk(node.right)

walk(root)
print(z)
"""
SELF, LEFT, RIGHT = "    z.append(node.val)\n", "    walk(node.left)\n", "    walk(node.right)\n"
ORDERS = {"pre": SELF + LEFT + RIGHT, "in": LEFT + SELF + RIGHT, "post": LEFT + RIGHT + SELF, "back": RIGHT + SELF + LEFT}

level("Trees", "Unit 8", words="Tree words", preorder="Preorder", inorder="Inorder", postorder="Postorder", levels="Level by level (BFS)", height="Height and counting", pick="Picking a traversal")


def words(q, code, hint, why, trees, diff=1):
    out("words", diff, code, hint, why, trees, q=q, pre=PRE, figure=draw, wrong=["1", "2", "3", "4", "0"])


words("This counts the leaves. What does it print?", """
def f(node):
    if node is None:
        return 0
    if not node.left and not node.right:
        return 1
    return f(node.left) + f(node.right)

print(f(root))
""", "A leaf has no children at all.", "Only nodes with no left and no right child count as leaves.", TREES)
mc("words", 1, "In this tree, which nodes are siblings?", "4 and 5", ["2 and 4", "1 and 3", "3 and 5"], "Siblings share a parent.", "4 and 5 both hang from 2. 2 and 3 are siblings too, because both hang from 1.", figure=draw("1, 2, 3, 4, 5"))
mc("words", 2, "A tree has 1 node. Counting edges, what is its height?", "0", ["1", "2", "None"], "How many edges are there from the root down to the deepest leaf?", "The root is also the leaf, so the longest path has no edges.")

for name, key, tip, reason in (("preorder", "pre", "Write a node down the moment you arrive.", "Preorder is node, left, right. The root always comes first."),
                               ("inorder", "in", "Go left as far as you can before writing anything.", "Inorder is left, node, right. In a binary search tree, it gives the values in sorted order."),
                               ("postorder", "post", "A node waits until both of its sides are finished.", "Postorder is left, right, node. The root always comes last.")):
    code = WALK.replace(ORDERS["pre"], ORDERS[key])
    out(name, 2, code, tip, reason, TREES, slips=[(ORDERS[key], ORDERS[k]) for k in ORDERS if k != key], pre=PRE, figure=draw)
mc("preorder", 1, "In preorder, when is a node visited?", "Before both of its subtrees", ["Between its left and right subtrees", "After both of its subtrees", "After every node on its level"], "pre means before.", "Preorder handles the node first, then everything on its left, then everything on its right.")
mc("inorder", 2, "You run inorder on a binary search tree. What do you get?", "The values from smallest to largest", ["The values level by level", "The root first", "The values in the order they were added"], "Where are the smaller values in a binary search tree?", "Everything smaller is on the left and everything bigger is on the right. Left, node, right visits them in order.")
mc("postorder", 2, "You want to delete every node of a tree, children before parents. Which order do you use?", "Postorder", ["Preorder", "Inorder", "Level by level"], "The parent has to be last.", "Postorder finishes both sides before it touches the node itself.")

BFS = """
z = []
q = deque([root])
while q:
    node = q.popleft()
    z.append(node.val)
    if node.left:
        q.append(node.left)
    if node.right:
        q.append(node.right)
print(z)
"""
out("levels", 2, BFS, "A queue serves the oldest one first.", "Children join the back of the line, so a whole level is finished before the next one starts.", TREES, slips=[("popleft()", "pop()"), (BFS.strip("\n"), WALK.strip("\n")), ("        q.append(node.left)\n    if node.right:\n        q.append(node.right)", "        q.append(node.left)")], pre=PRE + "\nfrom collections import deque", figure=draw)
bug("levels", 2, "This should list the values level by level.", """
def by_level(root):
    z = []
    q = deque([root])
    while q:
        node = q.popleft()
        z.append(node.val)
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
    return z
""", "q.popleft()", "q.pop()", ("by_level(grow([1, 2, 3, 4, 5]))", "[1, 2, 3, 4, 5]"), "Which end of the line should be served?", "pop takes the newest node, which turns the queue into a stack and dives deep first. popleft takes the oldest.", pre=TREE + "\nfrom collections import deque")

out("height", 2, """
def f(node):
    if node is None:
        return 0
    a = f(node.left)
    b = f(node.right)
    return 1 + max(a, b)

print(f(root))
""", "Each node adds 1 to its taller side.", "This counts the nodes on the longest path from the root down. Counting edges instead would give one less.", V("T", "1, 2, 3, 4, 5", "7", "3, 1, None, 2") , slips=[("max(a, b)", "a + b"), ("return 1 + max", "return max"), ("max(a", "min(a")], wrong=["1", "2", "3", "4"], pre=PRE, figure=draw)
order("height", 1, "height(node) should count the nodes on the longest path down.", """
def height(node):
    if node is None:
        return 0
    a = height(node.left)
    b = height(node.right)
    return 1 + max(a, b)
""", ["height(grow([1, 2, 3, 4]))", "height(None)"], "Which answers do you need before you can work out your own?", "An empty tree is 0. Otherwise get both sides first, take the taller one and add 1 for this node.", pre=TREE)
bug("height", 2, "This should count every node in the tree.", """
def count(node):
    if node is None:
        return 0
    a = count(node.left)
    b = count(node.right)
    return 1 + a + b
""", "    return 1 + a + b", "    return 1 + max(a, b)", ("count(grow([1, 2, 3, 4, 5]))", "5"), "Do both sides matter, or only the bigger one?", "max keeps only the taller side, which gives the height. To count nodes, add both sides and the node itself.", pre=TREE)
out("height", 2, """
def f(node):
    if node is None:
        return 0
    z = f(node.left) + f(node.right)
    if node.val % 2 == 0:
        z = z + node.val
    return z

print(f(root))
""", "Which nodes add something?", "Every node is visited, but only the even values are added.", TREES, slips=[("== 0:\n        z", "== 1:\n        z"), ("z + node.val", "z + 1"), ("    if node.val % 2 == 0:\n        z", "    if True:\n        z")], pre=PRE, figure=draw)

mc("pick", 2, "You need the smallest number of steps from the root to any leaf. Which search finds it first?", "Breadth first search", ["Preorder traversal", "Inorder traversal", "Postorder traversal"], "Which one looks at close nodes before far ones?", "BFS reaches every node at depth 1 before depth 2, so the first leaf it meets is the closest one.")
mc("pick", 1, "What does BFS use to remember which node comes next?", "A queue", ["A stack", "A set", "A sorted list"], "First come, first served.", "The oldest waiting node goes next. Depth first search uses a stack, or recursion, which uses the call stack.")
mc("pick", 2, "You want to make a copy of a tree. Which order lets you create each parent before its children?", "Preorder", ["Inorder", "Postorder", "None of them"], "The parent has to be first.", "Preorder visits the node before its subtrees, so there is always a parent to attach the children to.")

# ---------------------------------------------------------------- Unit 9
level("Breadth first search", "Unit 9", order="Level order by hand", queue="What is in the queue", write="Building BFS", rows="One level at a time", perlevel="One answer per level",
      side="Side views and zigzag", early="Stopping early", choose="Picking a traversal", cost="Time and memory of BFS")

MORE = V("T", "3, 9, 2, None, None, 5, 7", "1, 2, 3, None, 4, 5, 6", "8, 4, 6, 2, None, None, 1")
QUE = PRE + "\nfrom collections import deque"
KIDS = """    if node.left:
        q.append(node.left)
    if node.right:
        q.append(node.right)
"""
out("order", 1, BFS, "Finish a whole row before you go down.", "The queue hands nodes back in the order they arrived. So it visits the root, then its children from left to right, then the grandchildren.", MORE,
    slips=[("popleft()", "pop()"), (BFS.strip("\n"), WALK.strip("\n"))], pre=QUE, figure=draw)
mc("order", 1, "What is another name for breadth first search on a tree?", "Level order traversal", ["Inorder traversal", "Postorder traversal", "Binary search"], "Think about how it moves down the tree.", "BFS visits the tree one level at a time, from left to right, so it is also called level order.")
out("order", 2, BFS.replace(KIDS, """    if node.right:
        q.append(node.right)
    if node.left:
        q.append(node.left)
"""), "Which child joins the line first?", "The right child is added first, so every level comes out from right to left. The levels are still in order.", MORE,
    slips=[("popleft()", "pop()"), (BFS.replace(KIDS, """    if node.right:
        q.append(node.right)
    if node.left:
        q.append(node.left)
""").strip("\n"), BFS.strip("\n"))], pre=QUE, figure=draw)

out("queue", 2, """
q = deque([root])
i = 0
while i < @K:
    node = q.popleft()
""" + KIDS + """    i = i + 1
z = []
while q:
    z.append(q.popleft().val)
print(z)
""", "Write the line down. Cross out the front, add its children at the back.", "Each turn takes one node off the front and adds its children at the back. What is left is what would be visited next.",
    ({"T": "1, 2, 3, 4, 5", "K": 2}, {"T": "5, 3, 8, 1, 4, 7, 9", "K": 2}, {"T": "3, 9, 2, None, None, 5, 7", "K": 1}), slips=[("i < @K", "i < @K + 1"), ("i < @K", "i < @K - 1"), ("q.popleft()\n    if", "q.pop()\n    if")], pre=QUE, figure=draw)
mc("queue", 1, "In BFS, what goes into the queue before the loop starts?", "The root", ["Every leaf", "Nothing, it starts empty", "Every node in the tree"], "Where does the visit begin?", "The loop runs while the queue has something in it. If you never add the root, it ends right away.")

order("write", 2, "bfs(root) should return the values level by level. root is not empty.", """
def bfs(root):
    z, q = [], deque([root])
    while q:
        node = q.popleft()
        z.append(node.val)
        for kid in [node.left, node.right]:
            if kid:
                q.append(kid)
    return z
""", ["bfs(grow([1, 2, 3, 4, 5]))", "bfs(grow([7]))"], "You cannot use a node before you take it out of the line.", "Take one node off the front, save its value, then line up the children that exist. When the line is empty, every node was visited.", pre=TREE + "\nfrom collections import deque", keep=2)
mc("write", 2, "You add node.left to the queue without checking it first. What goes wrong?", "None gets in the queue, and None.val crashes", ["Every node on the left side is visited twice", "The order turns into preorder", "Nothing, None is skipped by itself"], "What is node.left for a leaf?", "A leaf's children are None. When None comes off the queue, reading its val raises AttributeError. Check before adding, or right after taking it out.")

ROWS = """
z = []
q = deque([root])
while q:
    row = []
    n = len(q)
    i = 0
    while i < n:
        node = q.popleft()
        row.append(node.val)
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
        i = i + 1
    z.append(row)
print(z)
"""
out("rows", 2, ROWS, "What does n count when a new row starts?", "At the start of each turn, the queue holds exactly one level. The inner loop takes out that many nodes, so each row is one level.", ({"T": "1, 2, 3, 4, 5", "W": "[[1, 2, 3], [4, 5]]"}, {"T": "3, 9, 2, None, None, 5, 7", "W": "[[3], [9, 2, 5, 7]]"}, {"T": "6, 2, 4", "W": "[[6, 2, 4]]"}),
    slips=[("i < n", "i < 1"), ("print(z)", "print(z[::-1])")], wrong=["@W"], pre=QUE, figure=draw)
bug("rows", 3, "This should return a list of levels.", """
def levels(root):
    z = []
    q = deque([root])
    while q:
        row = []
        n = len(q)
        i = 0
        while i < n:
            node = q.popleft()
            row.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
            i = i + 1
        z.append(row)
    return z
""", "        while i < n:", "        while i < len(q):", ("levels(grow([1, 2, 3, 4, 5]))", "[[1], [2, 3], [4, 5]]"), "Does the length of the line stay the same during the loop?", "The queue grows while you add children, so len(q) keeps changing. Save the size in n before the loop, and the row ends where the level ends.", pre=TREE + "\nfrom collections import deque")

TOP = ROWS.replace("        row.append(node.val)\n", "        row = max(row, node.val)\n").replace("    row = []\n", "    row = 0\n")
out("perlevel", 2, TOP, "What does row hold when a level is finished?", "row starts over for each level and keeps the biggest value it sees there.", TREES, slips=[("max(row, node.val)", "row + node.val"), ("max(row, node.val)", "row + 1"), ("max(row, node.val)", "node.val")], pre=QUE, figure=draw)
out("perlevel", 2, TOP.replace("max(row, node.val)", "row + 1").replace("print(z)", "print(max(z))"), "What is counted: levels, or nodes on a level?", "row counts the nodes on one level. The biggest count is the width of the tree.", MORE, slips=[("print(max(z))", "print(len(z))"), ("print(max(z))", "print(sum(z))")], wrong=["1", "2", "3", "4"], pre=QUE, figure=draw)

SIDE = ROWS.replace("z.append(row)", "z.append(row[-1])")
out("side", 2, SIDE, "Which value of each row is kept?", "The last node of each level is the one you see from the right side.", ({"T": "1, 2, 3, None, 4"}, {"T": "1, 2, 3, 4"}, {"T": "8, 4, 6, 2, None, None, 1"}), slips=[("row[-1]", "row[0]"), ("row[-1]", "max(row)"), ("row[-1]", "len(row)")], pre=QUE, figure=draw)
mc("side", 2, "Zigzag order reads one level left to right, the next one right to left. What is the simplest change to BFS by levels?", "Reverse every second row before you save it", ["Use a stack instead of the queue", "Add the right child first on every level", "Run inorder on every second level"], "Can the visiting order stay the same?", "The queue can work as always. Only the finished row is turned around on every second level.")
mc("side", 1, "You want the left side view of a tree. Which node of each level do you keep?", "The first one", ["The last one", "The smallest one", "The middle one"], "BFS goes through each level from left to right.", "The first node taken out on each level is the leftmost, so it is the one you see from the left.")

out("early", 2, """
q = deque([(root, 1)])
while q:
    node, d = q.popleft()
    if not node.left and not node.right:
        print(node.val, d)
        break
    if node.left:
        q.append((node.left, d + 1))
    if node.right:
        q.append((node.right, d + 1))
""", "Which leaf does it reach first?", "BFS goes down one level at a time, so the first leaf it meets is the closest to the root. It can stop there.", ({"T": "1, 2, 3, 4, 5"}, {"T": "5, 3, 8, None, None, 7, 9"}, {"T": "6, 2, 7, 1, 4, None, 9"}), slips=[("q.popleft()", "q.pop()"), ("(root, 1)", "(root, 0)")], wrong=["4 3", "7 3", "1 2", "9 3"], pre=QUE, figure=draw)
mc("early", 2, "You look for the leaf closest to the root in a huge tree. Why can BFS beat DFS here?", "It can stop at the first leaf it meets", ["It uses recursion, which is faster", "It never looks at the right side", "It sorts the leaves by depth first"], "What do you know about every node BFS has not reached yet?", "Everything still waiting is at the same depth or deeper. DFS may go all the way down one side before it finds a leaf near the top.")

mc("choose", 1, "You expect the answer to be close to the root. Which search do you pick?", "Breadth first search", ["Depth first search", "Inorder traversal", "Postorder traversal"], "Which one looks at the top of the tree first?", "BFS finishes the levels near the root before it goes deeper.")
mc("choose", 1, "You expect the answer to be deep in the tree, near the leaves. Which search usually gets there sooner?", "Depth first search", ["Breadth first search", "Level order traversal", "Binary search"], "Which one goes all the way down before it tries another path?", "DFS follows one branch to the bottom first. BFS has to visit every higher level before it gets there.")
mc("choose", 2, "You want to turn a binary search tree into a sorted list. Which traversal do you use?", "Inorder", ["Preorder", "Postorder", "Level order"], "Smaller values are on the left.", "Left, node, right reads a binary search tree from smallest to largest.")
mc("choose", 2, "You want to save a tree to a file so you can build it again from the top. Which order fits best?", "Preorder", ["Inorder", "Postorder", "Reverse inorder"], "Which node do you need first when you rebuild it?", "Preorder writes every parent before its children, so the tree can be built again in the same order.")
mc("choose", 2, "Which of these is NOT a depth first traversal?", "Level order", ["Preorder", "Inorder", "Postorder"], "Three of them use the call stack.", "Preorder, inorder and postorder all go deep first. Level order is breadth first and uses a queue.")

mc("cost", 1, "BFS visits a tree with n nodes. What is the time?", "O(n)", ["O(log n)", "O(n²)", "O(1)"], "How many times does each node enter and leave the queue?", "Every node goes in once and comes out once. Both are O(1) with a deque.")
mc("cost", 2, "When does the BFS queue use the most memory?", "When the tree is wide", ["When the tree is one long line", "When the values are sorted", "When there is only a root"], "What does the queue hold at any moment?", "The queue holds about one level. The bottom level of a full tree has about n / 2 nodes, so it can need O(n) memory.")
mc("cost", 2, "The tree is one long line with n nodes. Which uses more memory?", "Recursive DFS, which has n calls waiting", ["BFS, which has n nodes waiting in its queue", "Both of them use the same", "Neither of them uses any"], "How many nodes are on each level of a line?", "Each level has one node, so the BFS queue stays tiny. Recursive DFS goes n calls deep.")

# ---------------------------------------------------------------- Unit 10
level("Graphs", "Unit 10", vocab="Graph words", lists="Edges and adjacency lists", matrix="Adjacency matrix", bfs="Breadth first search", dfs="Depth first search",
      visited="Visited and components", paths="Shortest path and choosing")

mc("vocab", 1, "Which of these is a DAG?", "A → B, A → C, B → C", ["A → B, B → C, C → A", "A — B, B — C (no arrows)", "A → B, B → A"], "It needs arrows, and no way back to where you started.", "DAG means directed acyclic graph. In the right one, you can never return to a node you left.")
mc("vocab", 1, "A graph has the edges 0-1, 1-2 and 3-4, plus a node 5 with no edges. How many connected components are there?", "3", ["2", "4", "1"], "Does a node with no edges count?", "The groups are {0, 1, 2}, {3, 4} and {5}. A lonely node is a component of its own.")
mc("vocab", 1, "How is a graph different from a binary tree?", "A node can connect to any number of nodes, and cycles are allowed", ["Every graph has weights on its edges and exactly one root", "A graph cannot have arrows", "A graph is always sorted"], "What limits does a tree have?", "Tree nodes have at most two children and one root. Graphs have no root and no such limits.")

out("lists", 2, """
edges = [[0, 1], [0, 2], [1, 2], [2, 3]]
g = {0: [], 1: [], 2: [], 3: []}
for a, b in edges:
    g[a].append(b)
    g[b].append(a)
print(g[@A])
""", "Each edge is added in both directions.", "The graph has no arrows, so every edge shows up in two lists.", V("A", "2", "0", "1"), slips=[("    g[b].append(a)\n", ""), ("    g[a].append(b)\n", "")], wrong=["[0, 1]", "[1]", "[0, 1, 2]", "[3]", "[]"])
bug("lists", 1, "This should build the graph for one-way edges [from, to].", """
def build(n, edges):
    g = {}
    for i in range(n):
        g[i] = []
    for a, b in edges:
        g[a].append(b)
    return g
""", "        g[a].append(b)", "        g[b].append(a)", ("build(3, [[0, 1], [0, 2]])", "{0: [1, 2], 1: [], 2: []}"), "Whose list should the edge go in?", "g[a] lists where you can go from a. Writing g[b].append(a) turns every arrow around.")

out("matrix", 2, """
m = [[0, 1, 1],
     [1, 0, 0],
     [1, 0, 0]]
z = []
for j in range(3):
    if m[@A][j] == 1:
        z.append(j)
print(z)
""", "The row is where you are. The column is where you can go.", "Every 1 in row @A is a neighbor, and its position is the neighbor's number.", V("A", "0", "1", "2"), slips=[("z.append(j)", "z.append(m[@A][j])"), ("== 1", "== 0")], wrong=["[1, 2]", "[0]", "[]", "[0, 1]"])
mc("matrix", 2, "A graph has 1,000 nodes but only a few edges. Why is an adjacency list better than a matrix?", "The matrix would store a million cells, almost all 0", ["A matrix cannot store that many nodes in Python", "A list finds any exact edge in O(1), a matrix does not", "A matrix cannot show arrows"], "How big is the matrix?", "A matrix always takes n × n cells. A list only stores the edges that exist. The matrix does win at checking one exact edge.")

G = "g = {0: [1, 2], 1: [0, 3], 2: [0, 3],\n     3: [1, 2, 4], 4: [3]}\n"
GB = "\n" + G + """q = deque([@S])
seen = [@S]
while q:
    cur = q.popleft()
    for x in g[cur]:
        if x not in seen:
            seen.append(x)
            q.append(x)
print(seen)
"""
out("bfs", 2, GB, "Visit all the direct neighbors first.", "A queue finishes everything one step away before going two steps away.", ({"S": 0, "W1": "[0, 1, 3, 2, 4]", "W2": "[0, 2, 1, 3, 4]", "W3": "[0, 2, 3, 4, 1]"}, {"S": 3, "W1": "[3, 1, 0, 2, 4]", "W2": "[3, 4, 2, 1, 0]", "W3": "[3, 4, 2, 0, 1]"}, {"S": 4, "W1": "[4, 3, 1, 0, 2]", "W2": "[4, 3, 2, 1, 0]", "W3": "[4, 3, 2, 0, 1]"}), wrong=["@W1", "@W2", "@W3"], pre="from collections import deque")
order("bfs", 3, "bfs(g, s) should return the nodes in the order they are reached.", """
def bfs(g, s):
    seen, q = [s], deque([s])
    while q:
        cur = q.popleft()
        for x in g[cur]:
            if x not in seen:
                seen.append(x)
                q.append(x)
""" + "    return seen", ["bfs({0: [1, 2], 1: [0, 3], 2: [0], 3: [1]}, 0)", "bfs({7: []}, 7)"], "Take one from the line, then look at its neighbors.", "The start is marked and lined up first. Each turn serves one node and lines up the neighbors nobody has seen yet.", pre="from collections import deque", keep=2)

out("dfs", 2, "\n" + G + """seen = []
def go(cur):
    seen.append(cur)
    for x in g[cur]:
        if x not in seen:
            go(x)

go(@S)
print(seen)
""", "Follow the first new neighbor as far as it goes.", "Each call dives into a neighbor before looking at the next one. It only comes back at a dead end.", ({"S": 0, "W1": "[0, 1, 2, 3, 4]", "W2": "[0, 2, 1, 3, 4]", "W3": "[0, 2, 3, 4, 1]"}, {"S": 2, "W1": "[2, 0, 3, 1, 4]", "W2": "[2, 3, 0, 4, 1]", "W3": "[2, 3, 4, 1, 0]"}, {"S": 4, "W1": "[4, 3, 1, 2, 0]", "W2": "[4, 3, 2, 1, 0]", "W3": "[4, 3, 2, 0, 1]"}), wrong=["@W1", "@W2", "@W3"])
order("dfs", 2, "dfs(g, cur, seen) should visit everything it can reach, going deep first.", """
def dfs(g, cur, seen):
    seen.append(cur)
    for x in g[cur]:
        if x not in seen:
            dfs(g, x, seen)
    return seen
""", ["dfs({0: [1, 2], 1: [0, 3], 2: [0], 3: [1]}, 0, [])", "dfs({5: []}, 5, [])"], "Mark the node before or after visiting its neighbors?", "Mark the node first, so a neighbor cannot come straight back to it. Then go into each neighbor that is still new.")
mc("dfs", 1, "You take the BFS code and use a stack instead of the queue. What do you get?", "Depth first search", ["The same order as before", "The shortest path", "A crash"], "Which node comes out of a stack first?", "A stack gives you the newest node, so you keep going deeper. That is DFS.")

out("visited", 3, """
g = {@G}
seen = set()
z = 0
for s in g:
    if s in seen:
        continue
    z = z + 1
    stack = [s]
    while stack:
        cur = stack.pop()
        seen.add(cur)
        for x in g[cur]:
            if x not in seen:
                stack.append(x)
print(z)
""", "When does z go up?", "z goes up only when the search has to start from a node nobody has reached. So it counts the separate groups.",
    ({"G": "0: [1], 1: [0], 2: [3],\n     3: [2], 4: []"}, {"G": "0: [1], 1: [0, 2],\n     2: [1]"}, {"G": "0: [], 1: [], 2: [3],\n     3: [2]"}), slips=[("print(z)", "print(len(seen))")], wrong=["1", "2", "3", "4"])
mc("visited", 1, "What goes wrong if you search a graph without keeping track of visited nodes?", "A cycle can keep it going forever", ["It misses the start node", "It only finds leaves", "Nothing, it is just for speed"], "What if A leads to B and B leads back to A?", "The search would go back and forth between the same nodes. Trees do not have this problem, because they have no cycles.")
mc("visited", 2, "BFS from node 0 finished, but some nodes were never reached. How do you visit the rest?", "Start again from any node not yet visited", ["Run BFS from 0 a second time", "Switch to DFS and start from 0 again", "Sort the nodes first"], "Can you get from 0 to them at all?", "They are in another component, so no search from 0 can reach them.")

out("paths", 3, "\n" + G + """dist = {@S: 0}
q = deque([@S])
while q:
    cur = q.popleft()
    for x in g[cur]:
        if x not in dist:
            dist[x] = dist[cur] + 1
            q.append(x)
print(dist[@E])
""", "Each node is one step more than the node that found it.", "BFS reaches every node by a shortest path, so the first distance written down is the right one.", ({"S": 0, "E": 4}, {"S": 1, "E": 2}, {"S": 4, "E": 3}), wrong=["1", "2", "3", "4"], pre="from collections import deque")
mc("paths", 1, "Which search always finds the shortest path when every edge counts the same?", "Breadth first search", ["Depth first search", "Both of them", "Neither of them"], "Which one tries all short routes before long ones?", "BFS spreads out one step at a time. DFS may reach the target by a long route first.")
mc("paths", 2, "What is the time for BFS or DFS on an adjacency list with V nodes and E edges?", "O(V + E)", ["O(V × E)", "O(V²)", "O(log V)"], "How often is each node and each edge looked at?", "Each node is visited once and each edge is looked at once or twice.")

# ---------------------------------------------------------------- Unit 11
level("Grids and advanced graphs", "Unit 11", grid="Grids as graphs", fill="Flood fill and islands", backtrack="Backtracking", topo="Topological sort", heap="Heaps and priority queues",
      dijkstra="Dijkstra's algorithm", union="Union find")

out("grid", 1, """
rows, cols = 3, 4
r, c = @A
z = 0
for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
    nr, nc = r + dr, c + dc
    if 0 <= nr < rows and 0 <= nc < cols:
        z = z + 1
print(z)
""".replace("[(1, 0), (-1, 0), (0, 1), (0, -1)]", "MOVES"), "MOVES is down, up, right and left. Which ones stay on the grid?", "A corner has 2 neighbors, an edge has 3 and a cell in the middle has 4.", V("A", "0, 0", "1, 2", "2, 1"), wrong=["1", "2", "3", "4"], pre="MOVES = [(1, 0), (-1, 0), (0, 1), (0, -1)]", q="MOVES holds the four steps down, up, right and left. What does this print?")
bug("grid", 2, "This should say whether (r, c) is on the grid.", """
def inside(grid, r, c):
    if r < 0 or c < 0:
        return False
    if r >= len(grid):
        return False
    if c >= len(grid[0]):
        return False
    return True
""", "    if r < 0 or c < 0:", "    if r < 0 and c < 0:", ("inside([[1, 2], [3, 4]], -1, 1)", "False"), "Try stepping off just one side.", "and needs both to be negative. Going off one side is already outside. In Python this mistake is sneaky, because grid[-1] quietly gives the last row.")

out("fill", 3, """
g = [@G]
def sink(r, c):
    if r < 0 or c < 0:
        return 0
    if r >= len(g) or c >= len(g[0]):
        return 0
    if g[r][c] == 0:
        return 0
    g[r][c] = 0
    a = sink(r + 1, c) + sink(r - 1, c)
    b = sink(r, c + 1) + sink(r, c - 1)
    return 1 + a + b

print(sink(0, 0))
""", "Which 1s can you reach from the top left without moving diagonally?", "It counts the connected 1s, setting each one to 0 so that it is never counted twice.",
    ({"G": "[1, 1, 0],\n     [0, 1, 0],\n     [1, 0, 1]"}, {"G": "[1, 0, 1],\n     [1, 1, 1],\n     [0, 0, 1]"}, {"G": "[1, 0, 1],\n     [0, 1, 1]"}), wrong=["5", "1", "3", "6", "4"])
mc("fill", 2, "In a flood fill, why do you change the cell before visiting its neighbors?", "So the neighbors do not come straight back to it", ["To save memory while the grid is being read", "Because Python only visits cells that change", "So the order is left to right"], "Your neighbor also has you as a neighbor.", "The changed value works as a visited mark. Without it, two neighbors would call each other forever.")

out("backtrack", 3, """
z = []
def go(i, path):
    if i == len(items):
        z.append(path[:])
        return
    path.append(items[i])
    go(i + 1, path)
    path.pop()
    go(i + 1, path)

items = [@A]
go(0, [])
print(len(z), z[@K])
""", "For each item there are two choices: take it, or leave it.", "It takes the item, explores, undoes the choice and explores again. n items give 2ⁿ results, and the first one takes everything.",
    ({"A": "1, 2", "K": 1}, {"A": "1, 2, 3", "K": 1}, {"A": "4, 5", "K": 2}), slips=[("len(z)", "len(items)"), ("z[@K]", "z[0]"), ("z[@K]", "z[-1]")], wrong=["4 [1]", "8 [1, 2]", "4 [5]", "3 [1]"])
bug("backtrack", 3, "This should return every way to choose from items.", """
def choices(items):
    z = []
    def go(i, path):
        if i == len(items):
            z.append(path[:])
            return
        path.append(items[i])
        go(i + 1, path)
        path.pop()
        go(i + 1, path)
    go(0, [])
    return z
""", "z.append(path[:])", "z.append(path)", ("choices([1, 2])", "[[1, 2], [1], [2], []]"), "How many different lists are really stored?", "path is one list that keeps changing. Without the copy, z holds the same list many times, and it is empty at the end.")

out("topo", 3, """
g = {"a": ["c"], "b": ["c", "d"],
     "c": ["d"], "d": []}
need = {"a": 0, "b": 0, "c": 0, "d": 0}
for x in g:
    for y in g[x]:
        need[y] = need[y] + 1
print(need["@A"])
""", "Count the arrows that point at it.", "need is how many things must come first. Nodes with 0 can go right away.", V("A", "c", "d", "a"), wrong=["0", "1", "2", "3"])
mc("topo", 2, "Shirt before tie, tie before jacket, pants before shoes. Which order is not allowed?", "Tie, shirt, jacket, pants, shoes", ["Shirt, tie, jacket, pants, shoes", "Pants, shirt, shoes, tie, jacket", "Shirt, pants, tie, shoes, jacket"], "Check each rule against each order.", "The tie comes before the shirt. The other three respect every rule, because a graph can have many valid orders.")
mc("topo", 2, "Kahn's algorithm stops, but some nodes were never processed. What does that mean?", "The graph has a cycle", ["The graph has two components", "The start node was wrong", "The edges have weights"], "Why would a node never get down to 0 things to wait for?", "In a cycle, every node waits for another one, so none of them reaches 0.")

out("heap", 2, """
import heapq
h = []
for x in [@A]:
    heapq.heappush(h, x)
a = heapq.heappop(h)
b = heapq.heappop(h)
print(a, b, len(h))
""", "A heap always gives you the same end.", "heappop always takes out the smallest item left, whatever order they went in.", V("A", "5, 2, 8, 1", "9, 4, 4", "3, 7, 6, 2, 5"), slips=[("heapq.heappop(h)\nb = heapq.heappop(h)", "h.pop()\nb = h.pop()"), ("[@A]", "[@A][::-1]"), ("print(a, b", "print(b, a")])
order("heap", 3, "largest(nums, k) should return the k largest numbers.", """
def largest(nums, k):
    h, i = [], 0
    while i < len(nums):
        heapq.heappush(h, nums[i])
        if len(h) > k:
            heapq.heappop(h)
        i = i + 1
    return sorted(h)
""", ["largest([5, 1, 9, 3], 2)", "largest([4, 8, 6, 2, 7], 3)"], "What do you throw away when the heap gets too big?", "Push every number. When there are more than k, pop the smallest. What survives is the k largest, and the heap never grows past k + 1.", pre="import heapq", keep=2)
mc("heap", 2, "Python's heapq only gives the smallest item. How do you get the largest?", "Push the negative of each number", ["Push the items in reverse", "Call heappop twice", "Sort the heap after every push"], "What turns the largest into the smallest?", "The largest number has the smallest negative. Remember to flip the sign back when you pop it.")

out("dijkstra", 3, """
g = {"A": [("B", @X), ("C", 1)],
     "B": [("D", 1)],
     "C": [("B", 2), ("D", 7)],
     "D": []}
dist = {"A": 0}
h = [(0, "A")]
while h:
    d, cur = heapq.heappop(h)
    for x, w in g[cur]:
        if d + w < dist.get(x, 999):
            dist[x] = d + w
            heapq.heappush(h, (d + w, x))
print(dist["B"], dist["D"])
""", "Is going through C cheaper than going straight to B?", "A costs 0 and C costs 1. B is the cheaper of the direct edge and C plus 2. D is reached cheapest through B.", V("X", "4", "2", "9"), slips=[('dist["B"], dist["D"]', '@X, @X + 1'), ('dist["B"], dist["D"]', 'dist["B"], 8')], wrong=["3 8", "4 5", "9 10", "2 8"], pre="import heapq")
mc("dijkstra", 2, "Why does Dijkstra's algorithm use a priority queue instead of a normal queue?", "It always handles the cheapest known node next", ["It uses less memory than a normal queue", "It keeps the nodes in alphabetical order", "It turns negative weights positive"], "What does the shortest path mean when edges have weights?", "Fewer steps no longer means cheaper. Taking the cheapest node first means its cost is final.")
mc("dijkstra", 1, "Every edge has the same weight. What is the simplest way to find the shortest path?", "Breadth first search", ["Dijkstra's algorithm", "Depth first search", "Topological sort"], "Do you need a priority queue if every step costs the same?", "With equal weights, fewest steps is also cheapest, and BFS finds that.")

out("union", 3, """
p = [0, 1, 2, 3, 4]
def find(x):
    while p[x] != x:
        x = p[x]
    return x
def union(a, b):
    p[find(b)] = find(a)

union(0, 1)
union(2, 3)
union(@A)
print(find(3), find(4))
""", "Draw who points to whom. A root points to itself.", "union connects one root to the other, so the whole group gets the same root.", V("A", "1, 2", "3, 4", "0, 4"), slips=[("p[find(b)] = find(a)", "p[find(a)] = find(b)")], wrong=["0 4", "2 4", "2 2", "2 0", "3 4", "0 0"])
mc("union", 2, "find(a) and find(b) give the same root. What does that tell you?", "a and b are in the same group", ["a and b are joined by one edge", "a equals b", "The graph has no cycles"], "The root stands for the whole group.", "They are connected somehow, maybe through others. If you are about to add an edge between them, it would close a cycle.")

# ---------------------------------------------------------------- Unit 12
level("Dynamic programming", "Unit 12", idea="The idea", memo="Remembering answers", table="Filling a table", recurrence="The rule and the base cases", pickskip="Take it or skip it", grids="Two-way tables", knapsack="Knapsack")

mc("idea", 1, "When does dynamic programming help?", "When the same smaller problems keep coming back", ["When the list has already been sorted", "When every smaller problem is different", "When the answer is a string"], "What is there to gain from remembering?", "If a smaller problem comes up again, you look up its answer instead of working it out again.")
mc("idea", 2, "Simple recursive Fibonacci is O(2ⁿ). What is it if you store every answer?", "O(n)", ["O(2ⁿ)", "O(n²)", "O(log n)"], "How many different values of n are there to work out?", "There are only n different subproblems, and each one is now worked out once.")
mc("idea", 1, "What does bottom-up mean?", "Solve the smallest problems first and build up", ["Start with the full problem and call yourself", "Read the list from the end", "Sort the answers"], "Which one fills a table with a loop?", "Bottom-up starts from the base cases and loops up to the answer. Top-down starts from the big problem and uses recursion with stored answers.")

out("memo", 2, """
memo = {}
calls = 0
def fib(n):
    global calls
    calls = calls + 1
    if n <= 1:
        return n
    if n not in memo:
        memo[n] = fib(n - 1) + fib(n - 2)
    return memo[n]

print(fib(@A), calls)
""", "Each value is worked out once. How many calls does that take?", "Without the memo, calls would grow like 2ⁿ. With it, each new n makes only two calls.", V("A", "5", "6", "4"), slips=[("if n not in memo", "if True"), ("print(fib(@A), calls)", "print(fib(@A), len(memo))"), ("print(fib(@A), calls)", "print(fib(@A - 1), calls)")])
bug("memo", 2, "This should be fast because it remembers its answers.", """
def fib(n, memo):
    if n <= 1:
        return n
    if n in memo:
        return memo[n]
    z = fib(n - 1, memo) + fib(n - 2, memo)
    memo[n] = z
    return z
""", "    memo[n] = z", "    memo[z] = z", ("fib(8, {})", "21"), "Under which key will it look for the answer later?", "The answer for n has to be stored under n. Under any other key it is never found, or the wrong answer is.")

out("table", 1, """
n = @A
dp = [0] * (n + 1)
dp[1] = 1
dp[2] = 2
i = 3
while i <= n:
    dp[i] = dp[i - 1] + dp[i - 2]
    i = i + 1
print(dp[n])
""", "Fill in the list from left to right.", "Each spot is the sum of the two before it. This is the number of ways to climb n stairs taking 1 or 2 at a time.", V("A", "5", "6", "4"), slips=[("while i <= n", "while i < n"), ("print(dp[n])", "print(dp[n - 1])"), ("dp[2] = 2", "dp[2] = 1")], watch="i dp")
order("table", 3, "coins(kinds, n) should give the fewest coins that add up to n. 99 means not possible yet.", """
def coins(kinds, n):
    dp = [0] + [99] * n
    for a in range(1, n + 1):
        for c in kinds:
            if c <= a:
                new = dp[a - c] + 1
                dp[a] = min(dp[a], new)
    return dp[n]
""", ["coins([1, 3, 4], 6)", "coins([1, 5], 7)", "coins([2], 4)"], "To pay amount a with coin c last, which smaller answer do you need?", "For each amount, try every coin that fits. Using coin c costs one coin plus the best way to pay a - c, which is already in the table.", keep=2)
mc("table", 1, "dp[i] is the answer for i, and you need the answer for n. Why make the list n + 1 long?", "Positions start at 0, so dp[n] needs n + 1 spots", ["The last spot stores the running total of the others", "Python needs one empty spot at the end", "To make room for the total"], "How long is a list whose last position is 5?", "A list of length n ends at position n - 1. You need dp[0] through dp[n].")

out("recurrence", 2, """
def ways(n):
    dp = [1, 1, 2]
    i = 3
    while i <= n:
        x = dp[i-1] + dp[i-2] + dp[i-3]
        dp.append(x)
        i = i + 1
    return dp[n]

print(ways(@A))
""", "Each new value adds the last three.", "The base cases are 1, 1 and 2. After that, every spot is the sum of the three before it.", V("A", "4", "5", "3"), slips=[(" + dp[i-3]", ""), ("return dp[n]", "return dp[n - 1]"), ("return dp[n]", "return sum(dp)")], watch="i dp")
order("recurrence", 2, "climb(n) should give the number of ways to climb n stairs, 1 or 2 at a time.", """
def climb(n):
    dp = [1, 1]
    i = 2
    while i <= n:
        dp.append(dp[i - 1] + dp[i - 2])
        i = i + 1
    return dp[n]
""", ["climb(1)", "climb(4)", "climb(6)"], "Which answers do you know without any work?", "The base cases go in first. Then the loop builds each answer from the two before it.")

out("pickskip", 3, """
nums = [@A]
take = 0
skip = 0
i = 0
while i < len(nums):
    new = skip + nums[i]
    skip = max(skip, take)
    take = new
    i = i + 1
print(max(take, skip))
""", "You cannot take two in a row.", "take is the best total that uses this number, so the one before it was skipped. skip is the best total without it.", V("A", "6, 1, 2, 9, 4", "5, 1, 1, 5", "4, 10, 4"), slips=[("skip + nums[i]", "take + nums[i]"), ("print(max(take, skip))", "print(min(take, skip))"), ("skip = max(skip, take)", "skip = take")], wrong=["10", "8", "6"], watch="i take skip")
mc("pickskip", 2, "You are at item i and cannot take two in a row. dp[i] is the best total so far. Which rule is right?", "dp[i] = max(dp[i-1], dp[i-2] + nums[i])", ["dp[i] = dp[i-1] + nums[i]", "dp[i] = max(dp[i-1], dp[i-1] + nums[i])", "dp[i] = max(nums)"], "If you take item i, which earlier answer may you still use?", "Skipping keeps dp[i-1]. Taking adds nums[i] to dp[i-2], because item i-1 is off limits.")

out("grids", 2, """
dp = [[1] * @C for _ in range(@R)]
for r in range(1, @R):
    for c in range(1, @C):
        up = dp[r - 1][c]
        dp[r][c] = up + dp[r][c - 1]
print(dp[-1][-1])
""", "Draw the table. The first row and column are all 1.", "It counts the paths from the top left to the bottom right, going only right or down. Each cell is the one above plus the one on the left.", ({"R": 3, "C": 3}, {"R": 2, "C": 4}, {"R": 3, "C": 4}), slips=[("+ dp[r][c - 1]", "+ 1"), ("dp[-1][-1]", "dp[-1][-2]"), ("dp[-1][-1]", "sum(dp[-1])")])
mc("grids", 2, "dp[i][j] compares the first i letters of one word with the first j letters of another. The words have m and n letters. How many cells are there to fill?", "About m × n", ["About m + n", "About 2ᵐ", "Exactly m"], "How many pairs (i, j) are there?", "There is one cell for every pair, so the time and the memory are both O(m × n).")

KNAP = """
def best(w, v, cap):
    n = len(w)
    dp = [[0] * (cap + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for c in range(1, cap + 1):
            dp[i][c] = dp[i - 1][c]
            if w[i - 1] <= c:
                t = v[i - 1] + dp[i - 1][c - w[i - 1]]
                dp[i][c] = max(dp[i][c], t)
    return dp[n][cap]
""".replace("t = v[i - 1] + dp[i - 1][c - w[i - 1]]", "k = c - w[i - 1]\n                t = v[i - 1] + dp[i - 1][k]").replace("    dp = [[0] * (cap + 1) for _ in range(n + 1)]", "    dp = table(n + 1, cap + 1)")
TAB = "def table(a, b):\n    return [[0] * b for _ in range(a)]\n"
out("knapsack", 3, "\nweights = [@W]\nvalues = [@N]\nprint(best(weights, values, @C))\n", "Try the combinations that fit. The most valuable single item is not always the answer.", "Each item is used once or not at all. The best answer is the most valuable set that still fits.",
    ({"W": "1, 3, 4", "N": "15, 20, 30", "C": 4}, {"W": "2, 3, 4", "N": "3, 4, 6", "C": 5}, {"W": "5, 4, 6", "N": "10, 40, 30", "C": 10}), slips=[("best(weights, values, @C)", "max(values)"), ("best(weights, values, @C)", "sum(values)"), ("@C))", "@C - 1))")], pre=TAB + KNAP, q="best finds the highest total value that fits in the bag. Each item can be used once. What does this print?")
bug("knapsack", 3, "This should give the best value that fits. Each item can be used once. table makes a grid of zeros.", KNAP, "            if w[i - 1] <= c:", "            if w[i - 1] < c:", ("best([2], [9], 2)", "9"), "What if the item fills the bag exactly?", "An item that weighs exactly the space left still fits, so the test needs <=.", pre=TAB)
mc("knapsack", 2, "At item i there are two choices. What are they?", "Leave it and keep the old best, or take it and use what is left of the bag", ["Take half of it and move on, or take all of it and stop looking", "Start with the heaviest item and work down, or with the lightest and work up", "Sort the items by weight, or by value"], "0/1 means nothing in between.", "dp takes the bigger of the two. Taking the item adds its value to the best answer for the smaller space, without that item.")
