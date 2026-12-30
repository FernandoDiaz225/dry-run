"""Interview practice: 200 common entry-level questions, plus ordering and SQL questions checked by running them."""
from engine import level, mc, order, out, sql, sql_order

# ---------------------------------------------------------------- 1
level("Big O and data structures", "Interview 1", hash="Hash maps and sets", search="Binary search basics", lines="Stacks, queues and BFS", arrays="Arrays and linked lists",
      sorting="Sorting", loops="Reading the Big O of loops", trees="Trees and tries", heaps="Heaps", graphs="Graph facts", recursion="Recursion costs")
mc("hash", 1, "What is the average lookup time in a hash map?", "O(1)", ["O(log n)", "O(n)", "O(n log n)"], "Does it have to look through the other keys?", "The hash turns the key straight into a position, so the size of the map does not matter on average.")
mc("hash", 2, "What is the worst-case lookup in a hash map that uses linked-list chaining?", "O(n)", ["O(1)", "O(log n)", "O(n²)"], "What if every key lands in the same bucket?", "If all keys collide, the bucket is one long list and you walk through all n items.")
mc("hash", 1, "You check membership in a million items, thousands of times. What do you use?", "A set", ["A list", "A linked list", "A queue"], "Which one can answer without looking at every item?", "Membership in a set is O(1) on average. The other three scan the items one by one.")
mc("search", 1, "Binary search requires the data to be:", "Sorted", ["Unique", "In a linked list", "Even in length"], "How does it know which half to throw away?", "One look at the middle only tells you where to go if the smaller values are on one side.")
mc("search", 2, "About how many steps does binary search need for 1,000,000 items?", "20", ["100", "1,000", "500,000"], "How many times can you halve a million?", "2 to the power of 20 is about a million, so 20 halvings leave one item.")
mc("lines", 1, "Which structure is last in, first out?", "Stack", ["Queue", "Heap", "Array"], "Think of a pile of plates.", "The newest item is on top and comes off first. A queue is first in, first out.")
mc("lines", 1, "What does BFS normally use?", "A queue", ["A stack", "A heap", "A trie"], "Nodes are visited in the order they were found.", "First in, first out keeps closer nodes ahead of farther ones. With a stack you would get DFS.")
mc("arrays", 1, "Reading an array element by its index takes:", "O(1)", ["O(log n)", "O(n)", "O(n²)"], "Does it have to pass the elements before it?", "The address is the start plus index times item size. That is one calculation for any index.")
mc("arrays", 1, "Inserting at the head of a singly linked list takes:", "O(1)", ["O(log n)", "O(n)", "O(n log n)"], "How many arrows change?", "The new node points to the old head and becomes the head. Nothing else moves.")
mc("arrays", 2, "Appending to a dynamic array has what amortized cost?", "O(1)", ["O(log n)", "O(n)", "O(n²)"], "How often does it really have to copy everything?", "Growing copies all items, but the size doubles, so it happens rarely. Spread over all appends, each one is O(1).")
mc("arrays", 2, "Where does an array clearly beat a linked list?", "Random access by index", ["Inserting at the front", "Deleting the head", "Growing without copying"], "What does a linked list have to walk for?", "An array jumps straight to any index. A linked list has to follow the links from the start.")
mc("sorting", 1, "What is the worst-case time of merge sort?", "O(n log n)", ["O(n)", "O(log n)", "O(n²)"], "How many levels of halves, and how much work per level?", "There are log n levels, and merging takes n steps on each. It is the same for every input.")
mc("sorting", 2, "What is the worst-case time of standard quicksort?", "O(n²)", ["O(n)", "O(n log n)", "O(2ⁿ)"], "What if the pivot is always the smallest item?", "Bad pivots remove only one item each time, so there are n passes of about n steps. The average is O(n log n).")
mc("sorting", 2, "Which sort is stable in its standard form?", "Merge sort", ["Heapsort", "Quicksort", "Selection sort"], "Stable means equal items keep their order.", "When two items are equal, merging takes the left one first. The other three swap items over long distances.")
mc("sorting", 2, "How much extra space does standard merge sort need for an array?", "O(n)", ["O(1)", "O(log n)", "O(n²)"], "Where do the merged items go?", "Merging writes into a second array as long as the input. That is its main drawback next to heapsort or quicksort.")
mc("loops", 1, "One loop over n sits inside another loop over n. What is the time?", "O(n²)", ["O(n)", "O(2n)", "O(n log n)"], "Add or multiply?", "The inner loop runs n times for each of the n outer turns: n × n.")
mc("loops", 1, "What is the time of this loop?", "O(log n)", ["O(1)", "O(√n)", "O(n)"], "How many more turns if n doubles?", "n is cut in half every turn, so doubling n adds only one turn.", code="while n > 1:\n    n = n // 2")
mc("loops", 2, "What is the time of this code?", "O(n²)", ["O(n)", "O(log n)", "O(n log n)"], "Add up the inner turns: 0, 1, 2 and so on.", "The turns add up to n(n - 1) / 2. Big O drops the half and the smaller term.", code="for i in range(n):\n    for j in range(i):\n        print(i, j)")
mc("loops", 1, "A loop over n is followed by a separate loop over m. What is the time?", "O(n + m)", ["O(n × m)", "O(n²)", "O(log nm)"], "Is one inside the other?", "They run one after the other, so you add. You multiply only when one is inside the other.")
mc("loops", 1, "Simplify O(3n + 50).", "O(n)", ["O(3n)", "O(n + 50)", "O(1)"], "What still matters when n is a billion?", "Constants in front and constants added on are dropped. Only the shape of the growth stays.")
mc("trees", 1, "Searching a balanced binary search tree takes:", "O(log n)", ["O(1)", "O(n)", "O(n log n)"], "How much of the tree does one comparison rule out?", "Each step goes left or right and skips half of what is left.")
mc("trees", 2, "You insert already sorted values into a plain BST. Search becomes:", "O(n)", ["O(1)", "O(log n)", "O(n²)"], "Draw the tree for 1, 2, 3, 4.", "Every value goes to the right, so the tree is one long line, like a linked list. Self-balancing trees prevent this.")
mc("trees", 1, "In-order traversal of a BST gives the values in:", "Sorted order", ["Insertion order", "Level order", "Random order"], "Left side first. What is on the left?", "Smaller values are on the left, so left, node, right reads them from small to large.")
mc("trees", 1, "What is the best structure for prefix autocomplete?", "A trie", ["A stack", "A queue", "A min-heap"], "Words that start the same way could share a path.", "A trie stores one letter per step. After walking the prefix, every word below it is a suggestion.")
mc("trees", 2, "How many nodes are in a perfect binary tree with 4 levels?", "15", ["8", "16", "31"], "Add up the levels: 1, 2, 4 and so on.", "1 + 2 + 4 + 8 = 15. In general it is 2 to the number of levels, minus 1.")
mc("heaps", 1, "Peeking at the minimum of a min-heap takes:", "O(1)", ["O(log n)", "O(n)", "O(n log n)"], "Where is the smallest item kept?", "The minimum is always at the top. Removing it is what costs O(log n).")
mc("heaps", 2, "Inserting into a binary heap takes, at worst:", "O(log n)", ["O(1)", "O(n)", "O(n log n)"], "How far can the new item climb?", "It starts at the bottom and swaps with its parent until it fits. A heap has about log n levels.")
mc("graphs", 2, "How much space does an adjacency list use?", "O(V + E)", ["O(V²)", "O(E²)", "O(1)"], "What gets stored for each node and each edge?", "There is one list per node and one or two entries per edge. O(V²) is the adjacency matrix.")
mc("graphs", 2, "Dijkstra's algorithm can fail when a graph has:", "Negative edge weights", ["Cycles in it", "Very many nodes", "Undirected edges"], "It treats the cheapest known node as final. What could break that?", "A negative edge could later make a finished node cheaper. Bellman-Ford handles that case.")
mc("recursion", 2, "Naive recursive Fibonacci is roughly:", "O(2ⁿ)", ["O(n)", "O(n²)", "O(log n)"], "How many calls does each call make?", "Each call makes two more, and the same values are worked out over and over.")
mc("recursion", 1, "Recursion with no base case usually causes:", "A stack overflow", ["A deadlock", "A memory leak", "A syntax error"], "Where does each waiting call live?", "Every call adds a frame to the call stack until it is full. In Python you see RecursionError.")

# ---------------------------------------------------------------- 2
level("Which pattern solves it?", "Interview 2", hashmap="Hash map patterns", pointers="Two pointers", window="Sliding window", stack="Stack patterns", graph="Graph searches", weighted="Weighted paths and ordering",
      dynamic="Dynamic programming", onepass="One pass, keep the best", numbers="Tricks with numbers", binary="Halving", trees="Trees", pick="Heaps, sorting and backtracking", lists="Linked lists and LRU")
mc("hashmap", 1, "Two Sum on an unsorted array in O(n). What do you use?", "A hash map", ["Nested loops", "A stack", "Binary search"], "For each number you know exactly which partner you need.", "Store each number you pass with its position. Then checking for the partner is O(1).")
order("hashmap", 2, "two_sum(nums, target) should return the positions of two numbers that add up to target.", """
def two_sum(nums, target):
    seen, i = {}, 0
    while i < len(nums):
        need = target - nums[i]
        if need in seen:
            return [seen[need], i]
        seen[nums[i]] = i
        i = i + 1
""", ["two_sum([2, 7, 11, 15], 9)", "two_sum([3, 3], 6)", "two_sum([3, 2, 4], 6)"], "Look for the partner before or after you store the current number?", "Look first, then store. Otherwise a number could be paired with itself, as in [3, 2, 4] with target 6.", keep=2)
mc("hashmap", 2, "What is the fastest way to check that two strings are anagrams?", "Count the letters of both", ["Sort both and compare", "Compare all pairs of letters", "Reverse one and compare"], "What do two anagrams have in common?", "Counting is O(n). Sorting also works, but it is O(n log n).")
mc("hashmap", 3, "Count the subarrays that sum to k, with negative numbers allowed, in O(n). What do you use?", "Prefix sums and a hash map", ["A sliding window", "Sorting, then two pointers", "A stack of running sums"], "A subarray sum is the difference of two running totals.", "Count how often each running total appeared. At each step, add how often total - k was seen. A window fails because negatives can shrink the sum.")
mc("pointers", 1, "Two Sum on a sorted array with O(1) extra space. What do you use?", "Two pointers", ["A hash map", "BFS", "A heap"], "Sorted tells you which end to move.", "Start at both ends. Too small moves the left one, too big moves the right one.")
order("pointers", 1, "reverse(items) should turn a list around in place.", """
def reverse(items):
    l, r = 0, len(items) - 1
    while l < r:
        items[l], items[r] = items[r], items[l]
        l = l + 1
        r = r - 1
    return items
""", ["reverse([1, 2, 3, 4])", "reverse([5, 6, 7])"], "Swap first or move first?", "Swap the two ends, then step both inward. They stop when they meet in the middle.")
mc("window", 1, "Find the longest substring without repeating characters. Which pattern?", "Sliding window", ["Backtracking", "A heap", "Topological sort"], "You need a stretch of neighbors that grows and shrinks.", "Grow the window to the right. When a letter repeats, shrink from the left until it is gone.")
order("window", 3, "longest(s) should return the length of the longest stretch with no repeated letter.", """
def longest(s):
    l, r, z = 0, 0, 0
    while r < len(s):
        while s[r] in s[l:r]:
            l = l + 1
        z = max(z, r - l + 1)
        r = r + 1
    return z
""", ['longest("abcabcbb")', 'longest("bbb")', 'longest("pwwkew")', 'longest("")'], "Fix the window before you measure it.", "First shrink from the left until s[r] is new. Then measure the window, then grow it by one.", keep=2)
mc("stack", 1, "Check whether brackets are balanced. What do you use?", "A stack", ["A queue", "A heap", "Binary search"], "Which open bracket has to close first?", "The most recent open bracket must close first. That is last in, first out.")
mc("stack", 2, "For each day, find the next warmer day, in O(n). What do you use?", "A stack of days still waiting", ["A queue of the last 7 days", "Binary search on the days", "A hash map of temperatures"], "Which waiting days does a warm day answer first?", "Keep days that have not found a warmer one. A warm day pops every colder day off the top, and each day is pushed and popped once.")
mc("graph", 1, "Find the shortest path in an unweighted graph. What do you use?", "BFS", ["DFS", "Kadane's algorithm", "Union find"], "Every edge counts the same.", "BFS reaches every node by the fewest edges, because it finishes each distance before the next one.")
mc("graph", 1, "Count the islands in a grid. What do you use?", "A flood fill with DFS or BFS", ["Binary search on each row", "Kadane's algorithm", "Two pointers"], "Once you find land, what do you do with the land next to it?", "Each new piece of land starts a search that marks its whole island. The number of starts is the answer.")
mc("weighted", 1, "Find the shortest path when edges have non-negative weights. What do you use?", "Dijkstra's algorithm", ["Plain BFS", "Plain DFS", "Binary search"], "Fewest edges is not always cheapest.", "It always continues from the cheapest node so far, using a priority queue.")
mc("weighted", 2, "Order courses so prerequisites come first. What do you use?", "Topological sort", ["Sliding window", "Two pointers", "A heap"], "It is a graph with arrows.", "Take courses that have nothing left to wait for, one after another. If some are never free, there is a cycle.")
mc("weighted", 2, "Edges: A → B, A → C, B → D, C → D. Which is a valid topological order?", "A, C, B, D", ["B, A, C, D", "A, D, B, C", "D, C, B, A"], "Who has no arrow pointing in? Who has to wait for two others?", "A comes first and D last. B and C can go in either order.")
mc("dynamic", 1, "Find the fewest coins for an amount, with any set of coins. What do you use?", "Dynamic programming", ["A greedy choice", "Two pointers", "A stack"], "Does taking the biggest coin always work?", "Greedy can fail: with 1, 3, 4, it pays 6 as 4 + 1 + 1. Building up from smaller amounts finds 3 + 3.")
mc("dynamic", 2, "The coins are 1, 3 and 4. What is the fewest number of coins that make 6?", "2", ["1", "3", "4"], "Do not start with the biggest coin.", "3 + 3. Taking 4 first leads to 4 + 1 + 1, which is three coins.")
out("dynamic", 2, """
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
""", "Try the pairs that are not next to each other.", "This is House Robber: the best sum with no two neighbors. The best choice here gives @OUT.", ({"A": "2, 7, 9, 3, 1"}, {"A": "1, 2, 3, 1"}), slips=[("skip + nums[i]", "take + nums[i]"), ("print(max(take, skip))", "print(min(take, skip))")], wrong=["11", "10", "3"], watch="i take skip")
mc("dynamic", 2, "You climb 1 or 2 stairs at a time. How many ways are there to climb 5?", "8", ["5", "10", "13"], "The last move came from one stair below or from two below.", "ways(n) = ways(n - 1) + ways(n - 2): 1, 2, 3, 5, 8.")
mc("onepass", 2, "Which algorithm finds the maximum subarray sum in O(n)?", "Kadane's", ["Dijkstra's", "Floyd's", "Kahn's"], "At each number: go on, or start over?", "Kadane's keeps the best sum ending here. Dijkstra's is for paths, Floyd's for cycles, Kahn's for ordering.")
order("onepass", 2, "best_sum(nums) should return the largest sum of any stretch of neighbors.", """
def best_sum(nums):
    cur, z, i = nums[0], nums[0], 1
    while i < len(nums):
        cur = max(nums[i], cur + nums[i])
        z = max(z, cur)
        i = i + 1
    return z
""", ["best_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4])", "best_sum([-3, -1, -2])", "best_sum([5, 4, -1, 7, 8])", "best_sum([1, -5, 2])"], "Update the current sum before you compare it with the best.", "cur either adds the next number or starts over with it. z remembers the best cur so far.")
mc("onepass", 2, "What is the maximum subarray sum of [-2, 1, -3, 4, -1, 2, 1, -5, 4]?", "6", ["4", "5", "7"], "Start at the 4.", "4 - 1 + 2 + 1 = 6. Adding the -5 only makes it smaller.")
mc("onepass", 1, "Prices are [7, 1, 5, 3, 6, 4]. What is the best profit from one buy and one later sell?", "5", ["4", "6", "7"], "You have to buy before you sell.", "Buy at 1, sell at 6. Buying at 1 and selling at 7 is not allowed, because 7 comes earlier.")
order("onepass", 2, "profit(prices) should return the best profit from one buy and one later sell.", """
def profit(prices):
    low, z, i = prices[0], 0, 0
    while i < len(prices):
        low = min(low, prices[i])
        z = max(z, prices[i] - low)
        i = i + 1
    return z
""", ["profit([7, 1, 5, 3, 6, 4])", "profit([7, 6, 4])", "profit([2, 9, 1, 3])"], "What do you need to remember from the days before?", "Keep the lowest price so far. Selling today earns today's price minus that low.")
mc("numbers", 1, "An array holds 1 to n with one number missing. How do you find it in O(n) time and O(1) space?", "Expected sum minus actual sum", ["Sort it, then look for the gap", "Nested loops over 1 to n", "A set of the numbers"], "You know what the total should be.", "1 to n adds up to n(n + 1) / 2. Whatever is missing from that total is the number.")
mc("numbers", 2, "Every number appears twice except one. How do you find it in O(1) space?", "XOR everything together", ["Sort a copy of the list", "Count in a hash map", "Push them on a heap"], "Which operation makes two equal numbers cancel out?", "x ^ x is 0 and x ^ 0 is x. All pairs cancel, and the single number is left.")
mc("binary", 2, "What is the best time to search a rotated sorted array of distinct values?", "O(log n)", ["O(1)", "O(n)", "O(n log n)"], "Is at least one half still sorted?", "One side of the middle is always sorted, so you can tell whether the target is in it and drop the other half.")
mc("binary", 2, "Find the first bad version among n, where every later version is bad too. What do you use?", "Binary search", ["A hash map", "A stack", "Sliding window"], "All good, then all bad. What does one check tell you?", "The list is like good, good, bad, bad. One check in the middle tells you which half holds the border.")
mc("trees", 1, "You print a tree level by level. What do you use?", "A queue", ["A stack", "A heap", "A trie"], "Which nodes should come out first?", "That is BFS. Children wait behind the nodes of the current level.")
mc("trees", 2, "What is the correct way to validate a binary search tree?", "Pass a min and max range down", ["Compare each node only with its children", "Check that the height is balanced", "Count the nodes on each level"], "Can a node be fine for its parent but wrong for its grandparent?", "Every node must fit the limits set by all nodes above it. Checking only the children misses a bad grandchild.")
mc("pick", 2, "Track the k largest numbers in a stream. What do you use?", "A min-heap of size k", ["A max-heap of size k", "A stack of size k", "A trie of size k"], "Which of the k numbers do you throw out first?", "The smallest of the k is on top, so it is quick to compare and replace.")
mc("pick", 1, "What is the first step in Merge Intervals?", "Sort by start", ["Build a heap of ends", "Reverse the list", "Remove duplicates"], "When are overlapping intervals next to each other?", "After sorting by start, each interval can only overlap the last one you kept.")
mc("pick", 1, "Generate all permutations of a list. Which pattern?", "Backtracking", ["Greedy", "Binary search", "Sliding window"], "Choose, explore, then undo.", "Pick an item, go on with the rest, then take it back and try another one.")
mc("lists", 1, "Detect a cycle in a linked list with O(1) space. What do you use?", "Fast and slow pointers", ["A set of visited nodes", "Sorting the nodes", "Recursion over the nodes"], "Two runners on a round track.", "If there is a cycle, the fast one catches the slow one. A set works too, but it needs O(n) space.")
mc("lists", 1, "Find the middle of a linked list in one pass. What do you use?", "Slow and fast pointers", ["Count, then walk again", "A stack of the nodes", "Sort it first"], "When one is at the end, where is the other?", "Fast takes two steps for every one of slow, so slow is halfway when fast is done.")
mc("lists", 3, "An LRU cache with O(1) get and put uses:", "A hash map and a doubly linked list", ["An array and a stack side by side", "A heap ordered by last use", "A binary search tree alone"], "One part finds the item. What does the other part keep track of?", "The map finds the node at once. The list keeps the order of use, and a doubly linked node can be moved to the front in O(1).")

# ---------------------------------------------------------------- 3
level("Databases and SQL", "Interview 3", joins="Joins", keys="Keys and relationships", filters="WHERE, HAVING and NULL", normal="Normal forms", acid="Transactions", indexes="Indexes",
      groups="Grouping and counting", combine="UNION, DELETE and DROP", design="Design choices", danger="N+1 and injection", clauses="Order of a query")
mc("joins", 1, "What does an INNER JOIN return?", "Only the matching rows", ["All rows from both tables", "All rows from the left table", "Only rows with no match"], "What happens to a row with no partner?", "A row appears only if the ON condition finds a partner in the other table.")
mc("joins", 1, "What does a LEFT JOIN return?", "All left rows, with NULL where nothing matches", ["Only the rows that match in both tables", "All right rows, with NULL where nothing matches", "Every combination of the two tables"], "Which table may not lose any rows?", "Every row of the left table stays. The columns of the right table are NULL if there was no match.")
sql("joins", 2, """
SELECT people.name
FROM people
JOIN orders
ON orders.person_id = people.id
""", "Go through the orders one by one. Does each have a person?", "Ana has two orders, so she appears twice. Order 4 belongs to person 9, who does not exist, so it is left out.", slips=[("\nJOIN", "\nLEFT JOIN")], wrong=["Ana, Sam", "Ana, Ana, Sam, NULL", "Ana, Leo, Sam, Mia, Eli"])
sql("joins", 2, """
SELECT *
FROM people
LEFT JOIN orders
ON orders.person_id = people.id
""", "Everybody appears at least once. Who appears twice?", "Ana matches two orders. Sam matches one. Leo, Mia and Eli stay with NULLs. That is 2 + 1 + 3.", slips=[("LEFT JOIN", "JOIN")], wrong=["5", "7", "20"], rows=True)
mc("joins", 1, "A CROSS JOIN of a 3-row table and a 4-row table returns:", "12 rows", ["3 rows", "4 rows", "7 rows"], "Every row meets every row.", "3 × 4 = 12. There is no condition, so every combination is returned.")
sql("joins", 2, """
SELECT people.name
FROM people
LEFT JOIN orders
ON orders.person_id = people.id
WHERE orders.id IS NULL
""", "After a LEFT JOIN, what do the order columns hold for someone with no orders?", "The LEFT JOIN keeps everybody. Those with no order have NULL there, so this finds people without orders.", slips=[("IS NULL", "IS NOT NULL")], wrong=["No rows", "Leo", "Eli"])
mc("joins", 2, "How do you find customers with no orders?", "LEFT JOIN orders, then keep rows where orders.id IS NULL", ["INNER JOIN orders, then keep rows where orders.id = 0", "CROSS JOIN orders, then remove the duplicate rows", "GROUP BY orders"], "Which join keeps customers who have no match?", "An INNER JOIN drops exactly the customers you are looking for. LEFT JOIN keeps them and marks them with NULL.")
mc("keys", 1, "A primary key must be:", "Unique and not null", ["An integer", "Auto-incrementing", "A single column"], "What do you need to point at exactly one row?", "It identifies each row. It may be text, and it may be made of several columns.")
mc("keys", 1, "What does a foreign key do?", "It references a key, usually in another table", ["It encrypts a column so others cannot read it", "It makes every query on the table faster", "It forces a column to be unique"], "How does an order know its customer?", "It links rows together, and the database refuses a value that does not exist on the other side.")
mc("keys", 2, "How do you model students and courses, where both sides can have many?", "A junction table", ["A comma-separated column", "One giant table", "Two primary keys in students"], "Where would you store that one student takes one course?", "Each row of the junction table holds one student id and one course id. Things like the grade go there too.")
mc("filters", 1, "What is the difference between WHERE and HAVING?", "WHERE filters rows before grouping, HAVING filters groups", ["HAVING filters rows before grouping, WHERE filters groups", "They do the same, HAVING is only the older name", "WHERE only works on numbers"], "Which one can use COUNT(*)?", "The groups do not exist yet when WHERE runs. That is why conditions on COUNT or AVG go in HAVING.")
mc("filters", 1, "How do you find rows with no phone number stored?", "phone IS NULL", ["phone = NULL", "phone == NULL", "phone LIKE NULL"], "NULL means unknown. Is unknown equal to unknown?", "Comparing with = NULL gives unknown, never true, so no row is returned. IS NULL is the test for it.")
sql("filters", 2, """
SELECT name
FROM people
WHERE dept <> 'web'
""", "What is Eli's department, and can the database compare it?", "Eli's dept is NULL. NULL <> 'web' is unknown, not true, so he is left out. This surprises many people.", wrong=["Sam, Mia, Eli", "Eli", "Ana, Leo"])
mc("normal", 1, "What is the main goal of normalization?", "Less repeated data and fewer update errors", ["Faster reads with fewer joins", "Fewer tables to keep track of", "Encrypted columns for private data"], "What goes wrong if a city is stored in 500 rows and it changes?", "Each fact is stored once, so there is only one place to change it. Reads may need more joins.")
mc("normal", 1, "Which of these breaks first normal form (1NF)?", "A cell holding \"math, art, music\"", ["A cell holding NULL", "A key made of two columns", "A foreign key"], "How many values may one cell hold?", "1NF wants one value per cell. A list in a cell cannot be searched, joined or checked properly.")
mc("normal", 2, "What does second normal form (2NF) remove?", "Columns that depend on only part of the key", ["Columns that hold NULL in some of the rows", "Columns that are foreign keys", "Columns that depend on a non-key column"], "It only matters when the key has more than one column.", "That is called a partial dependency. The column belongs in its own table with the part of the key it depends on.")
mc("normal", 2, "What does third normal form (3NF) remove?", "Columns that depend on another non-key column", ["Columns that depend on only part of the key", "Rows that appear more than once in a table", "Keys made of two columns"], "Key → customer → city. Which step does not belong?", "That is a transitive dependency. City depends on the customer, so it belongs in the customers table.")
mc("normal", 3, "orders(order_id PK, customer_id, customer_city), where the city depends on the customer. Which form does it break first?", "3NF", ["1NF", "2NF", "None"], "The key is a single column. Can anything depend on part of it?", "With a one-column key, 2NF cannot be broken. The city depends on customer_id, which is not a key: that breaks 3NF.")
mc("normal", 3, "enrollment(student_id, course_id, grade, course_name) with the key (student_id, course_id). Which form does it break first?", "2NF", ["1NF", "3NF", "None"], "Do you need the student to know the course name?", "course_name depends only on course_id, which is part of the key. That is a partial dependency.")
mc("design", 1, "Why would you denormalize on purpose?", "To speed up reads by avoiding joins", ["To save space on the disk", "To enforce foreign keys", "To make writes simpler and faster"], "What does a normalized read often need?", "Storing a copy makes reads simple. The price is that every copy has to be kept up to date.")
mc("design", 2, "When is NoSQL often a good fit?", "Flexible schema and easy horizontal scaling", ["Complex joins across many tables", "Strict rules between related tables", "Normalized tables for reports"], "Which of these is a relational database already great at?", "Many NoSQL databases spread data over machines easily and do not need a fixed schema. Joins and strict relations are the strength of SQL.")
mc("acid", 1, "What does atomicity mean?", "All of a transaction happens, or none of it", ["All of the data is stored encrypted", "All reads are answered from memory", "Only one user can connect at a time"], "Money leaves one account. What if the power fails right then?", "If one step fails, the whole transaction is rolled back. It is the A in ACID.")
mc("acid", 1, "What does durability mean?", "Committed data survives a crash", ["Tables can never be dropped", "Queries never fail", "Data never changes"], "What may you count on after the database says committed?", "Once it is committed, it is safely stored, even if the server dies a second later. It is the D in ACID.")
mc("acid", 2, "What is a dirty read?", "Reading another transaction's uncommitted data", ["Reading data from a damaged part of the disk", "Reading the same row twice in one query", "Reading a table that has no index"], "What if the other transaction rolls back?", "You would have used data that never officially existed. The Read Committed level prevents it.")
mc("indexes", 1, "What is the trade-off of adding an index?", "Faster reads, slower writes, more storage", ["Slower reads, faster writes, less storage", "Faster reads and writes, more storage", "Faster writes, no change for reads"], "What has to be updated on every insert?", "The index is a second, sorted structure. It speeds up lookups, but each insert or update has to maintain it.")
mc("indexes", 2, "What is the most common default index structure in relational databases?", "B-tree", ["Linked list", "Stack", "Trie"], "It has to support ranges and sorting too.", "A B-tree stays balanced and sorted, so it is good for exact matches, ranges and ORDER BY.")
mc("indexes", 2, "There is an index on (last_name, first_name). Which filter benefits least?", "first_name = 'Ana'", ["last_name = 'Diaz'", "last_name LIKE 'Di%'", "last_name and first_name together"], "Think of a phone book.", "It is sorted by last name first. Without a last name, the matching rows are scattered all over it.")
mc("groups", 1, "The average salary per department needs:", "GROUP BY", ["ORDER BY", "DISTINCT", "LIMIT"], "You want one row for each department.", "GROUP BY dept makes one group per department, and AVG(salary) is worked out inside each.")
mc("groups", 1, "What is the difference between COUNT(*) and COUNT(email)?", "COUNT(email) skips NULLs", ["COUNT(*) skips NULLs", "COUNT(email) counts only different values", "There is no difference"], "What does each one look at?", "COUNT(*) counts rows. COUNT(email) counts rows where email is not NULL. For different values you need COUNT(DISTINCT email).")
sql("groups", 2, """
SELECT COUNT(*), COUNT(dept)
FROM people
""", "One of them looks inside the column.", "There are 5 rows. Eli's dept is NULL, so COUNT(dept) is 4.", slips=[("COUNT(dept)", "COUNT(*)"), ("COUNT(dept)", "COUNT(DISTINCT dept)")], wrong=["4 4"], tables=("people\nid name dept pay\n1  Ana  web  90\n2  Leo  web  70\n3  Sam  ops  70\n4  Mia  ops  50\n5  Eli  NULL 60",))
sql("groups", 2, """
SELECT dept, COUNT(*)
FROM people
WHERE pay >= 60
GROUP BY dept
HAVING COUNT(*) > 1
""", "First remove rows, then group, then remove groups.", "WHERE drops Mia. The groups are then web 2, ops 1 and NULL 1. HAVING keeps only web.", slips=[("WHERE pay >= 60\n", ""), ("\nHAVING COUNT(*) > 1", "")], wrong=["web 2, ops 2, NULL 1", "ops 2"], tables=("people\nid name dept pay\n1  Ana  web  90\n2  Leo  web  70\n3  Sam  ops  70\n4  Mia  ops  50\n5  Eli  NULL 60",))
sql("groups", 2, """
SELECT MAX(pay)
FROM people
WHERE pay < (SELECT MAX(pay) FROM people)
""", "Work out the part in brackets first.", "The inner query gives 90, the highest pay. The outer one finds the highest pay below that: the second-highest, even with ties.", slips=[("WHERE pay < (SELECT MAX(pay) FROM people)", ""), ("SELECT MAX(pay)\n", "SELECT MIN(pay)\n")], wrong=["60", "89"], tables=("people\nid name dept pay\n1  Ana  web  90\n2  Leo  web  70\n3  Sam  ops  70\n4  Mia  ops  50\n5  Eli  NULL 60",))
mc("combine", 1, "Which one removes the table itself?", "DROP", ["DELETE", "TRUNCATE", "UPDATE"], "Two of the others only empty it.", "DELETE removes rows, TRUNCATE removes all rows, and DROP removes the table with its structure.")
mc("combine", 1, "What is the difference between UNION and UNION ALL?", "UNION ALL keeps duplicates", ["UNION keeps duplicates", "UNION ALL sorts the rows", "There is no difference"], "Which one has less work to do?", "UNION removes duplicate rows, which takes extra work. If you know there are none, UNION ALL is faster.")
sql("combine", 2, """
SELECT pay FROM people WHERE dept = 'web'
UNION
SELECT pay FROM people WHERE dept = 'ops'
""", "web gives 90 and 70. ops gives 70 and 50. What about the 70s?", "UNION removes the second 70, so 90, 70 and 50 are left. UNION ALL would return 4 rows.", slips=[("UNION", "UNION ALL")], wrong=["2", "5"], rows=True, tables=("people\nid name dept pay\n1  Ana  web  90\n2  Leo  web  70\n3  Sam  ops  70\n4  Mia  ops  50\n5  Eli  NULL 60",))
mc("danger", 2, "What is the N+1 query problem?", "One query for a list, then one more for each item", ["One query that returns one row too many", "One table that has too many indexes on it", "A join that fails on the last row"], "You load 100 posts. How many queries load their authors?", "100 posts can turn into 101 queries. A join or one query with IN fixes it.")
mc("danger", 1, "What is the best defense against SQL injection?", "Parameterized queries", ["Hiding error messages", "Longer passwords", "More indexes"], "How do you keep user input from becoming part of the command?", "The query and the values are sent separately, so input is always treated as data.")
sql_order("clauses", 2, "Show departments with more than one person earning at least 50, biggest total pay first.", """
SELECT dept, SUM(pay)
FROM people
WHERE pay >= 50 AND dept IS NOT NULL
GROUP BY dept
HAVING COUNT(*) > 1
ORDER BY SUM(pay) DESC
""", "Filter rows, make groups, filter groups, then sort.", "The order is always FROM, WHERE, GROUP BY, HAVING, ORDER BY. Any other order is a syntax error.")
sql_order("clauses", 1, "Show the two best paid people who are not in ops.", """
SELECT name, pay
FROM people
WHERE dept <> 'ops'
ORDER BY pay DESC
LIMIT 2
""", "Which clause is always the last one?", "FROM picks the table, WHERE filters, ORDER BY sorts, and LIMIT cuts the sorted list at the end.")
mc("clauses", 2, "In which order does a database logically work through a query?", "FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY", ["SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY", "FROM, SELECT, WHERE, ORDER BY, GROUP BY, HAVING", "WHERE, FROM, HAVING, GROUP BY, SELECT, ORDER BY"], "It is not the order you write it in.", "SELECT comes late. That is why standard SQL does not let WHERE use a name you make up in SELECT, but ORDER BY can.")

# ---------------------------------------------------------------- 4
level("OOP and design", "Interview 4", pillars="The main ideas of OOP", methods="Overriding and overloading", abstract="Abstract classes and interfaces", relations="Is-a and has-a", solid="SOLID", patterns="Design patterns",
      basics="Classes and objects", quality="Good and bad structure")
mc("pillars", 1, "Hiding internal state behind methods is:", "Encapsulation", ["Inheritance", "Polymorphism", "Recursion"], "Think of a capsule.", "Others can only change the state through methods, so the class can protect its own rules.")
mc("pillars", 1, "Calling speak() on different objects and getting different behavior is:", "Polymorphism", ["Encapsulation", "Coupling", "Overloading only"], "The word means many forms.", "The caller uses one method name, and each object answers in its own way.")
mc("methods", 1, "What does overriding mean?", "A subclass redefines a method of its parent", ["Two methods share a name but not parameters", "A method is deleted from a class", "A method is made private"], "Which class has the final word?", "Same name and parameters, new behavior in the subclass.")
mc("methods", 1, "What does overloading mean?", "Same method name, different parameters", ["A subclass replaces a method", "A class has more methods than it needs", "A method is called too often"], "How does the compiler know which one you mean?", "The arguments decide which version runs. Java has it. Python does not: a second definition replaces the first.")
mc("methods", 2, "In Java: Animal a = new Dog(); a.speak(); Which version runs?", "Dog's version, if it overrides speak", ["Animal's version, because of the variable type", "Both versions, Animal's first", "Neither, it does not compile"], "Which counts: the type of the variable, or the object?", "Java looks at the real object when the program runs. This is called dynamic dispatch.")
mc("abstract", 2, "What can an abstract class have that a classic interface cannot?", "Instance fields", ["Method names", "Implementing classes", "Public methods"], "Which one can hold state?", "An abstract class can store data for each object and share finished code. A class can extend only one, but implement many interfaces.")
mc("abstract", 1, "What happens if you try to create an object of an abstract class?", "It is not allowed", ["It works like any class", "You get an empty object", "The object is read-only"], "Some of its methods may have no code yet.", "An abstract class is unfinished on purpose. You create objects of a subclass that fills in what is missing.")
mc("relations", 1, "\"A Dog is an Animal\" describes:", "Inheritance", ["Composition", "Aggregation", "Coupling"], "Is-a or has-a?", "Is-a points to inheritance: Dog extends Animal.")
mc("relations", 1, "\"A Car has an Engine\" describes:", "Composition", ["Inheritance", "Polymorphism", "Overriding"], "Is-a or has-a?", "Has-a points to composition: the car holds an engine object.")
mc("relations", 2, "Why do people say \"prefer composition over inheritance\"?", "Parts can be swapped without a rigid class tree", ["Inheritance is not supported in modern languages", "Composition always runs faster than inheritance", "Composition needs fewer objects"], "Which one ties two classes together more tightly?", "A subclass depends on the details of its parent. With composition you can change or replace one part and leave the rest alone.")
mc("solid", 1, "What does the S in SOLID mean?", "One class, one reason to change", ["Simple code, short methods", "Static methods, no state", "Shared state, fewer objects"], "S is for Single Responsibility.", "If a class handles both reports and emails, a change to one can break the other.")
mc("solid", 1, "The Open/Closed principle says classes should be:", "Open to extension, closed to modification", ["Open to everyone, closed to subclasses", "Open in tests, closed in production", "Open source, with closed data"], "How do you add a feature without touching code that works?", "You add new behavior with a new class instead of editing the old one.")
mc("solid", 2, "What does Liskov Substitution say?", "A subclass should work anywhere its parent does", ["A subclass should never add a new method", "An interface should have only one method", "A variable should be replaced by a constant"], "Put the child where the parent was expected. Does anything break?", "Code that uses the parent must not be surprised by a subclass.")
mc("solid", 2, "A mutable Square that extends Rectangle is the classic violation of:", "Liskov Substitution", ["Single Responsibility", "Interface Segregation", "Dependency Inversion"], "What happens if code sets the width and expects the height to stay?", "Setting the width of a Square also changes its height. Code written for a Rectangle breaks.")
mc("solid", 2, "Dependency Inversion says to depend on:", "Abstractions", ["Concrete classes", "Global variables", "Databases"], "What makes it easy to swap a real database for a fake one?", "High-level code uses an interface, so the details behind it can change.")
mc("patterns", 1, "What does a Singleton guarantee?", "A single instance of a class", ["Thread safety", "Only one method", "That it never changes"], "The name says it.", "Everyone shares one object. It is often criticized, because it acts like a global variable and makes testing harder.")
mc("patterns", 2, "What does the Factory pattern do?", "Creates objects without the caller naming the class", ["Copies objects that already exist in memory", "Keeps used objects so they can be used again", "Destroys objects that are not needed"], "Who decides which class is created?", "The caller asks for what it needs, and the factory picks the concrete class.")
mc("patterns", 1, "Notifying many subscribers when something changes is:", "Observer", ["Factory", "Singleton", "Adapter"], "Who is watching?", "The subject keeps a list of observers and tells each one. Event listeners work this way.")
mc("patterns", 2, "Swapping algorithms at runtime behind one interface is:", "Strategy", ["Singleton", "Observer", "Builder"], "You choose a plan.", "The code calls the interface, and you pass in the algorithm: for example, different ways to work out shipping costs.")
mc("basics", 1, "What is the difference between a class and an object?", "A class is the blueprint, an object is an instance", ["An object is the blueprint, a class is an instance", "A class only exists while the program runs", "There is no difference"], "Cookie cutter and cookie.", "One class can make many objects, each with its own data.")
mc("basics", 1, "What is a constructor's job?", "Initialize a new object", ["Free the memory", "Compile the class", "Inherit the methods"], "When does it run?", "It runs once when the object is created and sets its starting values. In Python that is __init__.")
mc("basics", 2, "What is special about a static method?", "It belongs to the class, not to an instance", ["It can be called only one time", "It can never be changed after a release", "It cannot be called from outside"], "Does it have a self or this?", "You call it on the class itself, and it cannot use the data of one object.")
mc("quality", 2, "What does the diamond problem come from?", "Multiple inheritance", ["Recursion", "Overloading", "Composition"], "Draw a class with two parents that share a parent.", "If both parents override the same method, which one counts? Java forbids it for classes. Python uses a fixed search order, the MRO.")
mc("quality", 1, "What does good design aim for?", "High cohesion, low coupling", ["Low cohesion, high coupling", "High cohesion, high coupling", "Low cohesion, low coupling"], "Inside a class things should belong together. Between classes?", "Each part does one clear job and knows as little as possible about the others.")

# ---------------------------------------------------------------- 5
level("Networking and the web", "Interview 5", url="From URL to page", tcp="TCP and UDP", status="Status codes: success and client", server="Status codes: redirects and servers", verbs="HTTP methods", secure="HTTPS and ports",
      state="Cookies, CORS and REST", layers="Layers and addresses", live="Live connections")
mc("url", 1, "You enter a URL and nothing is cached. What happens first?", "DNS lookup", ["TLS handshake", "HTTP request", "Page render"], "Your computer only knows a name. What does it need?", "The name has to become an IP address first. Then come TCP, TLS, the HTTP request and the page.")
mc("url", 2, "What is the right order when you open an https page?", "DNS, TCP, TLS, HTTP", ["TCP, DNS, HTTP, TLS", "TLS, TCP, DNS, HTTP", "DNS, HTTP, TCP, TLS"], "Address, connection, encryption, request.", "Find the address, connect, agree on encryption, then ask for the page.")
mc("tcp", 1, "What is the difference between TCP and UDP?", "TCP is reliable and ordered, UDP guarantees neither", ["UDP is reliable and ordered, TCP guarantees neither", "TCP is only for web pages, UDP only for email", "There is no difference"], "Which one would you want for a bank transfer?", "TCP resends lost data and keeps the order. UDP just sends, which is faster.")
mc("tcp", 2, "What is the order of the TCP handshake?", "SYN, SYN-ACK, ACK", ["ACK, SYN, SYN", "SYN, ACK, FIN", "GET, OK, ACK"], "Hello, hello I heard you, I heard you too.", "Three messages make sure both sides can send and receive.")
mc("live", 1, "What does a live video call usually prefer?", "UDP", ["FTP", "SMTP", "SSH"], "Is a late frame still useful?", "Waiting for a lost frame would freeze the call. With UDP it skips the frame and goes on.")
mc("live", 1, "What are WebSockets best for?", "Live chat", ["Static pages", "File storage", "Domain names"], "Who may speak first: only the browser, or the server too?", "The connection stays open, and both sides can send at any time.")
mc("status", 1, "What does 404 mean?", "The resource was not found", ["The server crashed", "You are not logged in", "The page moved"], "It starts with 4. Whose side is the problem on?", "4xx is a problem with the request. 404 says there is nothing at that address.")
mc("status", 2, "What is the difference between 401 and 403?", "401 means not logged in, 403 means not allowed", ["403 means not logged in, 401 means not allowed", "401 is a client error, 403 is a server error", "They mean the same"], "In which case would logging in help?", "401: the server does not know who you are. 403: it knows, and the answer is still no.")
mc("status", 1, "Which code fits best after creating a resource?", "201", ["200", "204", "302"], "It is a 2xx, but more exact than OK.", "201 is Created. 200 is a general OK and 204 means success with no content.")
mc("status", 2, "What does 429 mean?", "Too many requests", ["Not found", "Bad gateway", "Unauthorized"], "You hit a limit.", "A rate limiter answers with 429. Wait, then try again.")
mc("server", 1, "What do 5xx codes mean?", "Server-side errors", ["Client errors", "Redirects", "Success"], "4xx is you. 5xx is them.", "The request may be fine, but the server failed to handle it.")
mc("server", 2, "What is the difference between 301 and 302?", "301 is permanent, 302 is temporary", ["302 is permanent, 301 is temporary", "301 means created, 302 means found", "Both are client errors"], "Which one may a browser remember?", "After a 301, browsers and search engines go to the new address from then on. A 302 may change back.")
mc("server", 2, "What does 502 usually mean?", "A proxy got a bad answer from the server behind it", ["The browser sent a request that was too large", "The page was moved to another address", "The password was wrong"], "Bad Gateway. Who is the gateway?", "The proxy or load balancer is fine, but the app behind it crashed or sent nonsense.")
mc("verbs", 1, "Which method is not idempotent by definition?", "POST", ["GET", "PUT", "DELETE"], "Which one is risky to send twice?", "Idempotent means that repeating it changes nothing more. Two POSTs can create two orders.")
mc("verbs", 1, "What is the difference between PUT and PATCH?", "PUT replaces the whole resource, PATCH changes part", ["PATCH replaces the whole resource, PUT changes part", "PUT only reads the resource, PATCH creates it", "They do the same"], "What does a patch on a pair of jeans cover?", "With PUT you send the full new version. With PATCH you send only the fields that change.")
mc("secure", 1, "What does HTTPS add to HTTP?", "TLS encryption", ["Compression", "Caching", "More speed"], "What is the S for?", "TLS keeps others from reading or changing the traffic, and its certificate shows you reached the right server.")
mc("secure", 1, "What is the default port of HTTPS?", "443", ["22", "80", "3306"], "80 is the one without the S.", "443 is HTTPS, 80 is HTTP, 22 is SSH and 3306 is MySQL.")
mc("state", 2, "What does \"REST is stateless\" mean?", "Each request carries everything the server needs", ["The server never stores anything in a database", "The responses can never be stored in a cache", "The service has no user accounts"], "Does the server have to remember your last request?", "Any server can answer any request, because nothing about earlier ones is needed. That makes scaling easier.")
mc("state", 2, "How are cookies typically set?", "The server sends Set-Cookie and the browser stores it", ["The DNS server sends it along with the address", "The router stores it for every device at home", "The database pushes it to the page"], "Which header would you look for in the response?", "The browser then sends the cookie back with every request to that site.")
mc("state", 2, "Who enforces CORS rules?", "The browser", ["The database", "The router", "The DNS server"], "Why does the same request work in curl?", "The server only states who is allowed. The browser blocks the page from reading the answer. Tools like curl ignore it.")
mc("layers", 2, "At which OSI layer does IP work?", "Layer 3", ["Layer 2", "Layer 4", "Layer 7"], "It finds the way between networks.", "Layer 3 is the network layer: addresses and routing.")
mc("layers", 2, "At which OSI layer does TCP work?", "Layer 4", ["Layer 3", "Layer 5", "Layer 7"], "One above IP.", "Layer 4 is the transport layer. HTTP is on layer 7.")
mc("layers", 2, "Which of these is a private IP address?", "192.168.1.10", ["8.8.8.8", "1.1.1.1", "142.250.1.1"], "Which one have you seen in your router settings?", "192.168.x.x, 10.x.x.x and 172.16 to 172.31 are private. The others are public servers.")

# ---------------------------------------------------------------- 6
level("Operating systems", "Interview 6", threads="Processes and threads", deadlock="Deadlock", races="Race conditions", locks="Mutex and semaphore", memory="Stack, heap and leaks", virtual="Virtual memory",
      schedule="Scheduling", parallel="Concurrency and parallelism", bits="Binary numbers")
mc("threads", 1, "What do threads in the same process share?", "Heap memory", ["Nothing", "The stack", "Registers"], "Each thread needs its own place for its function calls.", "Every thread has its own stack and registers. The heap is shared, which is why locks are needed.")
mc("threads", 2, "Why is a thread cheaper to create than a process?", "It shares the memory of its process", ["It runs without any stack of its own", "It never has to wait for the CPU", "It is always written in C"], "What does a new process have to get that a thread already has?", "A new process gets its own address space. A new thread only needs a stack and registers.")
mc("deadlock", 1, "What is a deadlock?", "Threads wait on each other forever", ["The CPU gets too hot and slows down", "A thread finishes too early", "The memory is full"], "Two people in a doorway: after you, no, after you.", "Each one holds something the other needs, so nobody can go on.")
mc("deadlock", 3, "Which of these is not a condition for deadlock?", "Preemption being allowed", ["Mutual exclusion", "Hold and wait", "Circular wait"], "One of them would break the deadlock.", "The fourth condition is no preemption: a lock cannot be taken away. If it could, the deadlock would end.")
mc("deadlock", 2, "What is a common way to prevent deadlock?", "Always take locks in the same order", ["Start more threads than you need", "Give the program more memory", "Remove all of the functions"], "How do you make a circle of waiting impossible?", "If everyone takes lock A before lock B, nobody can hold B while waiting for A.")
mc("races", 1, "What does a race condition mean?", "The result depends on thread timing", ["The code runs too fast", "Two CPUs compete for power", "A loop never ends"], "Run it twice. Do you get the same answer?", "Two threads touch the same data without protection, so the order they happen to run in decides the result.")
mc("races", 2, "Two threads each run counter += 1 a thousand times with no lock. The final value:", "May be less than 2,000", ["Is always 2,000", "Is always 1,000", "Can be more than 2,000"], "One += is really read, add, write.", "Both can read the same old value, and then one of the two additions is lost.")
mc("locks", 2, "What is the difference between a mutex and a counting semaphore?", "A mutex lets one in, a semaphore up to N", ["A semaphore lets one in, a mutex up to N", "A semaphore only works on files", "They are the same"], "A bathroom key, or a parking lot with N spots?", "A mutex protects something only one thread may use. A semaphore limits how many may use it at once.")
mc("locks", 2, "What does holding a lock for too long cause?", "Other threads wait, so the program slows down", ["The operating system deletes the lock by itself", "The data in it becomes read-only", "The other threads crash"], "What are the others doing meanwhile?", "Only one thread makes progress at that spot. Keep the locked part as short as you can.")
mc("memory", 1, "In C or Java, where do a function's local primitive variables usually live?", "On the stack", ["On the heap", "On the disk", "Only in the cache"], "What disappears when the function returns?", "Each call gets a stack frame for its locals. It is gone when the function returns.")
mc("memory", 1, "What is a memory leak?", "Unneeded memory that is never released", ["Memory that was read after it was freed", "A broken RAM chip that loses its data", "A stack that got too deep"], "The program runs for days and keeps growing.", "It can happen with garbage collection too, for example when a list or cache keeps growing.")
mc("memory", 1, "What does very deep recursion risk?", "A stack overflow", ["A deadlock", "Starvation", "A race condition"], "Every call needs a frame.", "Frames pile up until the stack is full. A loop avoids that.")
mc("virtual", 2, "What does virtual memory do?", "Gives each process its own address space", ["Makes the graphics card share its memory", "Stores the most used data near the CPU", "Removes the need for any RAM"], "Can one program read another one's memory?", "Each process sees its own addresses, and the system maps them to real RAM or disk. That also keeps processes apart.")
mc("virtual", 2, "When does a page fault happen?", "The needed page is not in RAM right now", ["A file on the disk is damaged", "A web page takes too long to load", "A lock is already held"], "It is not always an error.", "The system pauses the program, loads the page from disk and goes on.")
mc("virtual", 2, "What is thrashing?", "The system spends most of its time swapping pages", ["The system deletes files to make some room", "The system runs only one process at a time", "The system loses its power"], "Too many programs, too little RAM.", "Pages are thrown out and needed again right away, so little real work gets done.")
mc("schedule", 1, "What is a context switch?", "Saving one task's state and loading another's", ["Changing from one user account to another", "Restarting the operating system", "Clearing all of the RAM"], "How does one CPU core run many programs?", "The registers and program counter are saved, so the task can go on later. It costs time.")
mc("schedule", 1, "What does round-robin scheduling give each process?", "A fixed time slice, in turn", ["Priority by its size", "As much time as it wants", "Exactly one turn"], "Like dealing cards.", "Each one runs for a short slice and then goes to the back of the line. Nobody is left out.")
mc("schedule", 2, "What is starvation?", "A thread never gets the resource it needs", ["A thread uses up all of the memory", "A thread crashes when it starts", "A thread finishes too fast"], "Others always go first.", "It can happen when high-priority threads keep coming. Raising the priority of threads that wait helps.")
mc("parallel", 2, "What is the difference between concurrency and parallelism?", "Concurrency is managing many tasks, parallelism is running them at once", ["Parallelism is managing many tasks, concurrency is running them at once", "Concurrency needs many cores, parallelism needs only one", "They are the same"], "One cook with three pots, or three cooks?", "One core can be concurrent by switching between tasks. Parallel work needs more than one core.")
mc("parallel", 1, "Downloading 1,000 files is mostly:", "I/O-bound", ["CPU-bound", "Memory-bound", "GPU-bound"], "What is the program doing most of the time?", "It waits for the network. Threads or async help, because others can work during the wait.")
mc("bits", 1, "What is the largest unsigned 8-bit number?", "255", ["127", "128", "256"], "There are 256 values, and one of them is 0.", "2 to the power of 8 is 256 values, from 0 to 255. 127 is the largest signed one.")
mc("bits", 1, "What is binary 1011 in decimal?", "11", ["7", "9", "13"], "The places are 8, 4, 2 and 1.", "8 + 0 + 2 + 1 = 11.")
out("bits", 2, """
n = @A
z = ""
while n > 0:
    z = str(n % 2) + z
    n = n // 2
print(z)
""", "Each new digit goes in front.", "The remainder by 2 is the last binary digit. The digits are found from right to left, so each goes in front.", ({"A": 6}, {"A": 13}, {"A": 10}), slips=[("str(n % 2) + z", "z + str(n % 2)")], wrong=["111", "1001", "1100"], watch="n z")

# ---------------------------------------------------------------- 7
level("Read the code", "Interview 7", names="Two names, one list", defaults="Default arguments", slices="Slices and ranges", operators="is, == and //", strings="Strings", calls="Recursive calls",
      loops="Sums and loops", holders="Dictionaries and sets", order="Stacks and queues", scope="Lambdas and loops", go="Go slices")
out("names", 1, "a = [1, 2]\nb = a\nb.append(3)\nprint(a)", "How many lists are there?", "Both names point to the same list, so the change shows up in both. a[:] or a.copy() would make a second list.", wrong=["[1, 2]", "[3]", "AttributeError"])
out("names", 3, "g = [[0] * 2] * 2\ng[0][0] = 5\nprint(g)", "How many inner lists were made?", "* 2 repeats the same inner list, so both rows are one object. Build each row in a loop instead.", wrong=["[[5, 0], [0, 0]]", "[[5, 5], [0, 0]]", "[[5, 5], [5, 5]]"])
out("defaults", 2, "def f(x, acc=[]):\n    acc.append(x)\n    return acc\n\nf(1)\nprint(f(2))", "When is the default list created?", "It is created once, when def runs, and shared by every call. Use acc=None and make the list inside.", wrong=["[2]", "[1]", "TypeError"])
out("slices", 1, "print([1, 2, 3, 4][1:3])", "Is the stop position included?", "It starts at position 1 and stops before position 3.", wrong=["[1, 2, 3]", "[2, 3, 4]", "[1, 2]"])
out("slices", 1, "print(list(range(0, 10, 3)))", "Count up by 3. When does it stop?", "0, 3, 6, 9. The next one would be 12, which is past the stop of 10.", wrong=["[0, 3, 6]", "[3, 6, 9]", "[0, 3, 6, 9, 12]"])
mc("operators", 1, "What is the difference between is and ==?", "is checks identity, == checks value", ["== checks identity, is checks value", "is checks the type, == checks the value", "They do the same"], "Two equal lists. Are they the same list?", "[1] == [1] is True, but [1] is [1] is False: two objects. Use is mainly for None.")
out("operators", 1, "print(7 // 2, 7 % 2)", "How many whole times does it fit, and what is left?", "2 fits in 7 three whole times, and 1 is left over.", wrong=["3.5 1", "4 1", "3 0"])
mc("strings", 1, "What happens here?", "TypeError", ["s becomes \"zbc\"", "Nothing, s stays \"abc\"", "IndexError"], "Can a string be changed?", "Strings cannot be changed in place. You have to make a new one: s = \"z\" + s[1:].", code='s = "abc"\ns[0] = "z"')
mc("strings", 1, "What does this check about s?", "It is a palindrome", ["It is sorted", "It is empty", "It is an anagram"], "What does [::-1] do?", "s[::-1] is s backwards. If both are equal, it reads the same in both directions.", code="def check(s):\n    return s == s[::-1]")
out("calls", 1, "def f(n):\n    if n <= 1:\n        return 1\n    return n * f(n - 1)\n\nprint(f(@A))", "Write it out as a product.", "Each call multiplies by its own n. This is the factorial.", ({"A": 4}, {"A": 5}), slips=[("n * f", "n + f"), ("n - 1", "n - 2")], wrong=["16"])
out("calls", 2, "def f(n):\n    if n == 0:\n        return 0\n    return n % 10 + f(n // 10)\n\nprint(f(@A))", "What do % 10 and // 10 do to a number?", "It adds the last digit and passes on the rest: the sum of the digits.", ({"A": 253}, {"A": 4071}), slips=[("n % 10 + f", "1 + f")], wrong=["@A", "352"])
mc("calls", 3, "Binary search uses hi = n - 1 and while lo < hi, and returns as soon as mid matches. What is the bug?", "It can skip the last remaining element", ["It always runs forever", "It only works on unsorted data", "It takes O(n) time"], "What happens when lo and hi are the same?", "With one item left, lo equals hi and the loop ends without checking it. It should be lo <= hi.")
out("loops", 1, "x = 0\nfor i in range(1, 5):\n    x = x + i\nprint(x)", "Which numbers does range(1, 5) give?", "1 + 2 + 3 + 4. The 5 is not included.", wrong=["15", "5", "6"])
out("loops", 2, "for i in range(5):\n    if i == 3:\n        break\nelse:\n    print(\"done\")\nprint(i)", "When does the else of a loop run?", "The else of a loop runs only if there was no break. Here it breaks at 3, so only 3 is printed.", wrong=["done\n4", "done\n3", "4"])
mc("holders", 1, "What does this print?", "None", ["KeyError", "0", "An empty string"], "This is the safe way to look up a key.", "get returns None for a missing key, or the second argument if you give one. d[\"b\"] would raise KeyError.", code='d = {"a": 1}\nprint(d.get("b"))')
out("holders", 1, "print(len({1, 2, 2, 3, 3, 3}))", "What kind of braces are these?", "It is a set, so repeats count once: 1, 2 and 3.", wrong=["6", "2", "1"])
out("order", 2, "s = []\ns.append(1)\ns.append(2)\ns.append(3)\ns.pop()\ns.append(4)\ns.pop()\nprint(s.pop())", "Draw the pile after every line.", "The first pop takes 3 and the second takes 4. That leaves 1 and 2, with 2 on top.", wrong=["1", "3", "4"])
out("order", 2, "from collections import deque\nq = deque([5, 6, 7])\nq.popleft()\nq.append(8)\nprint(q.popleft())", "Who is at the front after 5 leaves?", "5 leaves first, 8 joins the back, and 6 is next at the front.", wrong=["5", "7", "8"])
out("scope", 3, "fs = [lambda: i for i in range(3)]\nprint(fs[0]())", "When does the lambda look at i?", "It looks up i when it is called. By then the loop is over and i is 2, for all three. lambda i=i: i keeps each value.", wrong=["0", "1", "NameError"])
out("scope", 2, "x = 1\ndef f():\n    x = 5\n\nf()\nprint(x)", "Which x does the function change?", "The assignment inside creates a new local x. The outer one stays 1 unless you write global x.", wrong=["5", "None", "NameError"])
mc("go", 2, "This is Go. What is s[0] at the end?", "9", ["1", "0", "It does not compile"], "Does a slice copy the data?", "t looks at the same array as s, so the change shows in both. Use copy or append to a new slice to separate them.", figure="s := []int{1, 2, 3}\nt := s[:2]\nt[0] = 9")
mc("go", 3, "This is Go. What are s[2] and len(s) at the end?", "9 and 3", ["3 and 3", "9 and 4", "3 and 4"], "t has room for one more item. Whose array is it?", "t has length 2 but capacity 3, so append writes 9 into the shared array and changes s[2]. The length of s does not change.", figure="s := []int{1, 2, 3}\nt := s[:2]\nt = append(t, 9)")

# ---------------------------------------------------------------- 8
level("Backend and system design", "Interview 8", scaling="Scaling", caching="Caching", queues="Queues and retries", identity="Logins and tokens", passwords="Storing passwords", tradeoffs="CAP and microservices",
      events="Event sourcing", limits="Limits and slow databases")
mc("scaling", 1, "What does horizontal scaling mean?", "More machines", ["A bigger machine", "A wider table", "Less traffic"], "Add another server, or upgrade the one you have?", "Vertical scaling is a bigger machine, which has a limit. Horizontal means sharing the load over many.")
mc("scaling", 1, "What does a load balancer do?", "Spreads traffic across servers", ["Stores the user sessions", "Compresses the files", "Encrypts the database"], "Who decides which server answers you?", "It also stops sending traffic to a server that is down.")
mc("caching", 2, "How does the cache-aside pattern work?", "Check the cache, on a miss read the database and store it", ["Write only to the cache, and never read the database", "Keep every value in the cache, and never let it expire", "Cache only in the browser of the user"], "Who fills the cache?", "The app does it. The hard part is removing or updating the entry when the data changes.")
mc("caching", 1, "What does a CDN mainly do?", "Serves content from places near the users", ["Runs the SQL queries of the app", "Manages the logins of all the users", "Balances threads on a server"], "Why does an image load fast in Tokyo and in Phoenix?", "Copies of images, scripts and pages wait on servers around the world.")
mc("queues", 1, "Why send emails through a queue?", "The request returns fast and failures can retry", ["The emails are encrypted on their way", "The app does not need a database any more", "The addresses do not have to be checked"], "Should a user wait for the mail server?", "The request only adds a job. A worker sends the email and tries again if it fails.")
mc("queues", 2, "What does an idempotency key on a payment request do?", "Keeps a retry from charging twice", ["Encrypts the card number", "Speeds up the checkout", "Logs the customer in"], "The network drops and the app sends the request again.", "The server remembers the key. If it sees it again, it returns the first result and does not charge.")
mc("identity", 1, "What is the difference between authentication and authorization?", "Who you are, and what you may do", ["What you may do, and who you are", "Both mean logging in with a password", "One is for users, one for servers"], "Showing your ID, or having the right ticket?", "Authentication comes first: it proves who you are. Authorization then checks your permissions.")
mc("identity", 2, "What is a typical JWT?", "A signed token that carries claims", ["An encrypted copy of the password", "A key to the database", "A table of sessions"], "Can someone read what is inside?", "It is signed, not hidden: anyone can usually read it, but nobody can change it unnoticed. Never put secrets in it.")
mc("passwords", 1, "How should you store passwords?", "With a salted, slow hash like bcrypt", ["As plain text in a private table", "In Base64", "With an MD5 hash and no salt"], "What should a thief get if the database leaks?", "Slow makes guessing expensive, and the salt makes equal passwords look different. Argon2 is another good choice.")
mc("passwords", 2, "What does a salt protect against?", "One precomputed table cracking many passwords", ["Someone guessing that the password is 123456", "A person looking over your shoulder", "A server that is turned off"], "Two users have the same password. Do they have the same hash?", "A salt is a random value for each user. The same password gives different hashes, so each one must be attacked separately.")
mc("tradeoffs", 2, "During a network partition, CAP says you choose between:", "Consistency and availability", ["Speed and cost", "SQL and NoSQL", "Caching and storage"], "Two halves cannot talk. Do you answer with old data, or not at all?", "Consistency refuses to answer when it is unsure. Availability answers, maybe with old data.")
mc("tradeoffs", 1, "What is a real drawback of microservices?", "More operational and network complexity", ["They cannot be scaled one by one", "They only allow one language", "They cannot have an API"], "A function call became a network call.", "Calls can now fail or be slow, and there is more to deploy and watch. Small teams often do better with one app.")
mc("events", 2, "What does event sourcing store?", "Every change as an event, and derives the state", ["Only the current state, and overwrites the old", "Only the errors, and ignores the rest", "Calendar events, and sends reminders"], "A bank account: the balance, or every transaction?", "Replaying the events gives the current state, and the full history is kept.")
mc("events", 3, "An event-sourced app has millions of events per account. How do you keep loading fast?", "Save a snapshot and replay only newer events", ["Delete the oldest events every night", "Store the events in random order", "Replay everything twice to be safe"], "Do you have to start from zero every time?", "A snapshot is the state at one point in time. The events stay, so the history is not lost.")
mc("limits", 1, "What does rate limiting do?", "Caps how many requests a client can make in a period", ["Caps how large a file can be when it is uploaded", "Caps how many people work on a project", "Slows down the database"], "What does status 429 tell you?", "It protects the service from abuse and from one client using it all.")
mc("limits", 2, "Your database is overloaded by reads. What is a good first step after fixing slow queries?", "Caching or read replicas", ["Removing the indexes", "Adding foreign keys", "Switching languages"], "How can fewer reads reach the main database?", "A cache answers repeated reads, and replicas share the rest. Replicas can be slightly behind.")

# ---------------------------------------------------------------- 9
level("Git, testing, Python and Go", "Interview 9", history="Rebase and revert", flow="Pull and CI", kinds="Unit and integration tests", safety="Regression tests and mocks", python="Python facts", routines="Goroutines and channels", gotypes="Interfaces and defer")
mc("history", 2, "Compared with merge, what does rebase do?", "Replays your commits on a new base", ["Deletes the branch afterward", "Always adds a merge commit", "Undoes your last commits"], "Which one gives a straight line of history?", "The commits are written again, so they get new ids. Do not rebase commits that others already use.")
mc("history", 2, "What is the safest way to undo a commit already pushed to a shared branch?", "git revert", ["git reset --hard and a force push", "Deleting the repo", "git stash"], "Which one does not rewrite history?", "Revert adds a new commit that undoes the old one. A force push would break the history others have.")
mc("flow", 1, "What does git pull do by default?", "Fetches and integrates the changes", ["Only fetches the changes", "Pushes, then merges the branch", "Clones the repo again"], "It is two commands in one.", "It runs git fetch and then merges, or rebases if you set it up that way.")
mc("flow", 1, "What does continuous integration mean?", "Building and testing every change automatically", ["Deploying the app exactly once a year", "Merging without running any of the tests", "Working on weekends"], "What runs when you push?", "Problems show up minutes after a change, while it is still small.")
mc("kinds", 1, "What does a unit test check?", "One small piece on its own", ["The whole app", "Only the screens", "The server uptime"], "How small is a unit?", "It tests one function or class without a real database or network, so it is fast.")
mc("kinds", 1, "What does an integration test check?", "That components work together", ["The code style", "One function on its own", "How fast you type"], "The API and the database each work. Do they work with each other?", "It uses the real connection between parts. It is slower, but finds what unit tests cannot.")
mc("safety", 1, "What does a regression test make sure of?", "Something that worked still works", ["The code runs faster than before", "Users like the design", "Old code is deleted"], "You fix one thing. What about the rest?", "When you fix a bug, add a test for it, so it cannot come back unnoticed.")
mc("safety", 1, "What is a mock in testing?", "A fake stand-in for a real dependency", ["A copy of the production server", "A test that is slow on purpose", "A test written as a joke"], "Should a test send a real email?", "The mock acts like the real thing, and you can check how it was called.")
mc("python", 2, "In standard CPython, what does the GIL mean?", "One thread runs Python bytecode at a time", ["No program may use more than one thread", "Global variables cannot be changed", "Imports are stored in a cache"], "Do threads speed up heavy math in Python?", "Threads still help with waiting, like downloads. For heavy math use several processes. Newer versions also have a build without the GIL.")
mc("python", 1, "What is the difference between a tuple and a list?", "A tuple cannot be changed", ["A list cannot be changed", "A tuple cannot hold strings", "There is no difference"], "Which one could be a dictionary key?", "A list can grow and change. A tuple is fixed, so it can be a key if everything in it is fixed too.")
mc("routines", 1, "What is a goroutine?", "A lightweight thread run by the Go runtime", ["A process run by the operating system", "A loop that never ends", "A package for the network"], "You can start a hundred thousand of them.", "Go spreads many goroutines over a few real threads. You start one with the word go.")
mc("routines", 2, "What happens when you send on an unbuffered Go channel?", "It blocks until someone receives", ["It never blocks, the value waits", "The value is dropped", "The program panics"], "There is no room to store the value.", "Sender and receiver meet at the same moment. If nobody ever receives, that goroutine is stuck.")
mc("gotypes", 2, "How does a Go type satisfy an interface?", "By having the required methods", ["By writing implements", "By inheriting from it", "By registering itself"], "There is no keyword for it.", "It happens automatically. A type can fit an interface that was written later, in another package.")
mc("gotypes", 1, "When does defer in Go run a call?", "When the surrounding function returns", ["Right away, before the next line", "In a new goroutine", "Only when the program ends"], "Where would you put file.Close()?", "Deferred calls run at the end of the function, the last one first, even after an early return.")
