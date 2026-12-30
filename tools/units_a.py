"""Units 1 to 6. Original questions on the same concepts as the course."""
from engine import bigo, bug, level, mc, order, out

V = lambda key, *values: tuple({key: v} for v in values)  # noqa: E731

# ---------------------------------------------------------------- Unit 1
level("Python basics", "Unit 1", functions="Functions, print and f-strings", branches="Choosing between cases", indexing="Indexing and valid positions",
      total="Adding up a total", transform="Changing every item", keep="Keeping some items", count="Counting with a condition", numbering="Loops with numbering and range",
      modulo="Remainders with %", check="Checking a whole list", build="Building a string", positions="Collecting indices", inplace="Changing a list in place", twoplaces="Two positions at once")

out("functions", 1, """
def add(a, b):
    a + b

print(add(@A))
""", "Look for what the function gives back.", "There is no return, so the sum is thrown away. A function without return gives back None.",
    V("A", "4, 2", "10, 5"), slips=[("    a + b", "    return a + b")], wrong=["0", "It crashes"])
out("functions", 2, """
def tag(name, n):
    z = f"{name}-{n + 1}"
    return z

n = @A
print(tag("bus", n), n)
""", "Two different things are both called n.", "Inside the braces n + 1 is worked out and used, but nothing is assigned. The n outside keeps its value.",
    V("A", "4", "9", "19"), slips=[("{n + 1}", "{n}"), ("print(tag(\"bus\", n), n)", "print(tag(\"bus\", n), n + 1)"), ("{n + 1}", "n + 1")])

out("branches", 1, """
def size(n):
    if n > 10:
        z = "big"
    elif n > 5:
        z = "medium"
    else:
        z = "small"
    return z

print(size(@A))
""", "Check the edges: is the comparison > or >=?", "The first true test wins. With >, the number itself does not count: 10 > 10 is False.",
    V("A", "10", "11", "5"), wrong=["big", "medium", "small", "None"])
bug("branches", 2, "This should return go for green, slow for yellow and stop for anything else.", """
def light(color):
    if color == "green":
        z = "go"
    elif color == "yellow":
        z = "slow"
    else:
        z = "stop"
    return z
""", "    elif color", "    if color", ('light("green")', "go"), "Follow green all the way down. How many separate decisions are there?",
    "With a second if, green passes the first test and then falls into the else of the second one, which replaces go with stop. elif makes it one decision.")

out("indexing", 1, """
def pick(items, n):
    if n < 0 or n >= len(items):
        return None
    return items[n]

print(pick(["a", "b", "c"], @A))
""", "How many items are there, and what is the last valid position?", "Three items have positions 0, 1 and 2. Anything else is caught by the guard and gives None.",
    V("A", "3", "2", "-1"), wrong=["a", "b", "c", "None", "IndexError"])
bug("indexing", 1, "This should return the last item, or None for an empty list.", """
def last(items):
    if len(items) == 0:
        return None
    z = items[len(items) - 1]
    return z
""", "items[len(items) - 1]", "items[len(items)]", ("last([4, 7, 9])", "9"), "Try it by hand with a list of 3 items.",
    "Positions start at 0, so the last one is len(items) - 1. Using len(items) goes one past the end and crashes with IndexError.")

out("total", 1, """
nums = [@A]
i = 1
z = 0
while i < len(nums):
    z = z + nums[i]
    i = i + 1
print(z)
""", "Where does i start?", "i starts at 1, so the first number is skipped.", V("A", "5, 2, 8, 1", "9, 4, 4, 3", "10, 1, 2, 6"),
    slips=[("i = 1\n", "i = 0\n"), ("z = 0", "z = nums[0] * 2"), ("len(nums)", "len(nums) - 1")], watch="i z")
out("total", 2, """
nums = [@A]
i = 0
z = 0
while i < len(nums):
    z = z + nums[i]
    i = i + 2
print(z)
""", "Which positions does i land on?", "i moves by 2, so only positions 0, 2, 4 and so on are added.", V("A", "3, 9, 4, 1, 6", "7, 2, 5, 8", "1, 6, 2, 6, 3"),
    slips=[("i + 2", "i + 1"), ("i = 0\n", "i = 1\n")], watch="i z")
order("total", 1, "total(nums) should add up the numbers.", """
def total(nums):
    i = 0
    z = 0
    while i < len(nums):
        z = z + nums[i]
        i = i + 1
    return z
""", ["total([4, 5, 6])", "total([])"], "What must exist before the loop can start?",
      "The counter and the result are set up first. Inside the loop, use nums[i] before moving i. The return waits until the loop is over.")

out("transform", 1, """
nums = [@A]
z = []
i = 0
while i < len(nums):
    z.append(nums[i] + i)
    i = i + 1
print(z)
""", "What is added to each number is not always the same.", "Each number gets its own position added: +0, +1, +2 and so on.",
    V("A", "5, 5, 5", "1, 2, 3, 4", "10, 8, 6"), slips=[("nums[i] + i", "nums[i] + 1"), ("nums[i] + i", "nums[i] + i + 1"), ("nums[i] + i", "nums[i]")], watch="i z")
bug("transform", 2, "This should return a new list with every number doubled.", """
def doubled(nums):
    z = []
    i = 0
    while i < len(nums):
        z.append(nums[i] * 2)
        i = i + 1
    return z
""", "        z.append(nums[i] * 2)", "        z = z.append(nums[i] * 2)", ("doubled([1, 2, 3])", "[2, 4, 6]"), "What does append give back?",
    "append changes the list and gives back None. Assigning that to z throws the list away, and the next append crashes.")

out("keep", 1, """
nums = [@A]
z = []
i = 0
while i < len(nums):
    if nums[i] > nums[0]:
        z.append(nums[i])
    i = i + 1
print(z)
""", "Write down the number everything is compared with.", "Only numbers strictly bigger than the first one are kept. Equal is not bigger.",
    V("A", "4, 7, 4, 2, 9", "6, 1, 8, 6, 7", "3, 3, 5, 0, 4"), slips=[("> nums[0]", ">= nums[0]"), ("> nums[0]", "< nums[0]"), ("append(nums[i])", "append(i)")], watch="i z")
mc("keep", 1, "You have a list of prices and need a new list with only the ones under 20. Which pattern is it?", "Filter: keep some items", ["Accumulate: build one total", "Find the best: track a winner", "Nest for pairs: compare every two"],
   "What does the result look like: one number, or a shorter list?", "The result is a list made of some of the original items. An if inside the loop decides which ones to keep.")
mc("keep", 2, "You need the cheapest price in a list. Which pattern is it?", "Find the best: track a winner", ["Filter: keep some items", "Accumulate: build one total", "Nest for pairs: compare every two"],
   "How many things do you need to remember while you loop?", "Keep one best so far and replace it whenever you see something better.")

out("count", 1, """
nums = [@A]
i = 0
z = 0
while i < len(nums):
    if nums[i] % 2 == 1:
        z = z + 1
    i = i + 1
print(z)
""", "Is it adding the numbers, or adding 1?", "z goes up by 1 for each odd number. It counts them; it does not add them.",
    V("A", "3, 4, 7, 10", "2, 8, 5, 1, 9", "6, 6, 11"), slips=[("z + 1", "z + nums[i]"), ("== 1", "== 0")], watch="i z")
bug("count", 1, "This should count the scores of 70 or more.", """
def passing(scores):
    i = 0
    z = 0
    while i < len(scores):
        if scores[i] >= 70:
            z = z + 1
        i = i + 1
    return z
""", "    return z", "        return z", ("passing([90, 50, 75])", "2"), "How many times does the loop really go around?",
    "The return is indented into the loop, so the function ends after looking at one score. It belongs after the loop.")

out("numbering", 1, """
todo = ["eat", "code", "@A"]
i = 0
while i < len(todo):
    print(f"{i + 1}. {todo[i]}")
    i = i + 1
""", "What is i the last time around?", "The last position is 2, and the label shows i + 1, which is 3.", V("A", "rest", "read"),
    slips=[("{i + 1}", "{i}"), ("todo[i]}", "todo[i - 1]}"), ("{i + 1}", "{i + 2}")], q="What is the last line this prints?", last=True)
out("numbering", 2, """
print(list(range(@A)))
""", "The stop value itself is never included.", "range takes start, stop and step. It stops before reaching the stop value.",
    ({"A": "2, 11, 3", "B": "2, 12, 3"}, {"A": "0, 10, 5", "B": "0, 11, 5"}, {"A": "5, 1, -1", "B": "5, 0, -1"}), slips=[("@A", "@B")])

out("modulo", 1, """
n = @A
z = 0
while n > 0:
    z = z + n % 10
    n = n // 10
print(z)
""", "n % 10 is the last digit. n // 10 removes it.", "Each time around, the last digit is added and then dropped. The result is the sum of the digits.",
    V("A", "472", "905", "138"), slips=[("z + n % 10", "z + 1"), ("z + n % 10", "z * 10 + n % 10"), ("z + n % 10", "n % 10")], watch="n z")
out("modulo", 1, """
print(@A % @B, @A // @B)
""", "One gives how many whole times it fits. The other gives what is left over.", "% is the remainder and // is the whole number of times.",
    ({"A": 17, "B": 5}, {"A": 4, "B": 6}, {"A": 24, "B": 8}), slips=[("print(@A % @B, @A // @B)", "print(@A // @B, @A % @B)"), ("@A // @B", "@A / @B"), ("print(@A % @B,", "print(@A // @B,")])

out("check", 2, """
def all_even(nums):
    i = 0
    while i < len(nums):
        if nums[i] % 2 == 0:
            return True
        else:
            return False
    return True

print(all_even([@A]))
""", "How many numbers does it look at before it returns?", "Both branches return, so only the first number is ever checked. A real check may only return True after the loop.",
    V("A", "2, 3, 5", "4, 6, 7", "3, 2, 2"), wrong=["True", "False", "None", "It crashes"])
order("check", 2, "all_even(nums) should be True only if every number is even.", """
def all_even(nums):
    i = 0
    while i < len(nums):
        if nums[i] % 2 == 1:
            return False
        i = i + 1
    return True
""", ["all_even([2, 4])", "all_even([2, 3, 4])", "all_even([])"], "One bad number is enough to know the answer. When can you be sure of True?",
      "Return False the moment you find an odd number. True has to wait until every number has been checked.")

out("build", 1, """
s = "@A"
z = ""
i = 0
while i < len(s):
    z = s[i] + z
    i = i + 1
print(z)
""", "Is the new letter put before or after what you already have?", "Each letter goes in front, so the word comes out backwards.",
    V("A", "code", "loop", "stack"), slips=[("s[i] + z", "z + s[i]"), ("s[i] + z", "s[i]"), ("s[i] + z\n", "s[i] + z + s[i]\n")], watch="i z")
out("build", 2, """
s = "@A"
parts = s.split("-")
print(" ".join(parts), len(parts))
""", "How many pieces are there after the split?", "split cuts at every dash and drops the dashes. join puts the pieces back together with a space between them.",
    V("A", "to-do-list", "a-b-c-d", "one-two"), slips=[('" ".join', '"-".join'), ("len(parts)", "len(s)"), ('" ".join', '"".join')])
out("build", 2, """
s = "@A"
s.upper()
print(s.strip("!"))
""", "Does calling a method change the string itself?", "Strings never change. upper() made a new string that nobody kept, so s is still lowercase. strip only cleans the two ends.",
    V("A", "!hi!you!", "!!go!on"), slips=[("s.upper()", "s = s.upper()"), ('s.strip("!")', 's.replace("!", "")'), ('s.strip("!")', "s")])

out("positions", 1, """
def find_all(items, x):
    z = []
    i = 0
    while i < len(items):
        if items[i] == x:
            z.append(i)
        i = i + 1
    return z

print(find_all([@A], @B))
""", "Look at what goes inside append.", "It collects i, the position, and not the item. Positions start at 0.",
    ({"A": "5, 2, 5, 8", "B": 5}, {"A": "1, 3, 3, 1, 3", "B": 3}, {"A": "7, 2, 9, 7", "B": 7}), slips=[("append(i)", "append(i + 1)"), ("append(i)", "append(items[i])"), ("== x", "!= x")], watch="i z")
bug("positions", 1, "This should return the positions of the word cat.", """
def cats(words):
    z = []
    i = 0
    while i < len(words):
        if words[i] == "cat":
            z.append(i)
        i = i + 1
    return z
""", "            z.append(i)", "            z.append(words[i])", ('cats(["cat", "dog", "cat"])', "[0, 2]"), "Read the goal again: positions, or words?",
    "Appending words[i] gives a list of cats. The position is i.")

out("inplace", 2, """
nums = [@A]
i = 1
while i < len(nums):
    nums[i] = nums[i] + nums[i - 1]
    i = i + 1
print(nums)
""", "The number on the left may already have changed.", "Each number adds the one before it, which already holds the total so far. That makes a running sum.",
    V("A", "1, 2, 3, 4", "5, 1, 1, 2", "2, 0, 3"), slips=[("i = 1\n", "old = nums[:]\ni = 1\n"), ("+ nums[i - 1]", "+ nums[0]"), ("+ nums[i - 1]", "+ i"), ("+ nums[i - 1]", "* 2")], watch="i nums")
out("inplace", 2, """
a = [@A]
b = a
b.append(9)
print(a, len(b))
""", "How many lists were created?", "b = a does not copy anything. Both names point to the same list, so the 9 shows up in both.",
    V("A", "1, 2", "4", "3, 3, 3"), slips=[("b = a", "b = a[:]"), ("len(b)", "len(b) - 1"), ("print(a, len(b))", "print(b[:-1], len(a) - 1)")])

out("twoplaces", 2, """
nums = [@A]
n = len(nums) // 2
z = []
i = 0
while i < n:
    z.append(nums[i])
    z.append(nums[i + n])
    i = i + 1
print(z)
""", "Work out n first, then see which two items each turn uses.", "Each turn takes one item from the first half and its partner from the second half.",
    V("A", "1, 2, 3, 4, 5, 6", "7, 8, 0, 1", "4, 5, 6, 1, 2, 3"), slips=[("nums[i + n]", "nums[i + 1]"), ("nums[i + n]", "nums[len(nums) - 1 - i]"), ("z.append(nums[i])\n    z.append(nums[i + n])", "z.append(nums[i + n])\n    z.append(nums[i])")], watch="i z")
bug("twoplaces", 2, "This should count how many numbers are bigger than the one before them.", """
def ups(nums):
    i = 0
    z = 0
    while i < len(nums) - 1:
        if nums[i + 1] > nums[i]:
            z = z + 1
        i = i + 1
    return z
""", "len(nums) - 1:", "len(nums):", ("ups([1, 4, 2, 6])", "2"), "Which positions does the last turn read?",
    "The loop reads nums[i + 1], so i has to stop one early. Otherwise the last turn reads past the end.")

# ---------------------------------------------------------------- Unit 2
level("Dictionaries, sets and nesting", "Unit 2", setting="Setting and updating keys", getting="Getting values safely", frequency="Counting with a dictionary",
      looping="Looping over a dictionary", sets="Sets", nested="Nested lists and dictionaries", loops="Nested loops", best="Finding the smallest or largest")

out("setting", 1, """
d = {"a": 1, "b": 2}
d["c"] = @A
d["a"] = d["a"] + d["c"]
print(d["a"], len(d))
""", "Which line adds a key, and which one changes a key?", "c is new, so the dictionary grows to 3 keys. a already exists, so its value is replaced.",
    V("A", "5", "10", "0"), slips=[("len(d)", "len(d) - 1"), ("d[\"a\"] = d[\"a\"]", "d[\"d\"] = d[\"a\"]"), ("d[\"a\"] + d", "d[\"b\"] + d")])
out("setting", 2, """
d = {}
words = ["hi", "yo", "hey", "ok"]
i = 0
while i < len(words):
    d[len(words[i])] = words[i]
    i = i + 1
print(d[2])
""", "What happens when the same key is set again?", "hi, yo and ok all use key 2. Each one replaces the last, so only the final one is left.", slips=[("d[2]", "d[3]")], wrong=["hi", "yo", "hey", "['hi', 'yo', 'ok']"], watch="i d")

out("getting", 1, """
d = {"x": 3, "y": 8}
print(d.get("@A", 0) + d.get("y"))
""", "Is that key in the dictionary?", "get gives the value if the key exists. If not, it gives the default, which is 0 here.",
    V("A", "x", "z"), slips=[('"@A", 0', '"@A", 1')], wrong=["8", "11", "KeyError", "None", "3"])
mc("getting", 1, 'd = {"a": 1}. What is the difference between d["q"] and d.get("q")?', 'd["q"] crashes and d.get("q") gives None', ['Both give None', 'Both crash with KeyError', 'd["q"] gives None and d.get("q") crashes'],
   "One of the two is the safe way.", "Square brackets raise KeyError when the key is missing. get returns None, or the default you pass as its second argument.")
out("getting", 2, """
d = {"a": 1, "b": 2, "c": 3}
x = d.pop("@A", 0)
print(x, len(d))
""", "pop does two things.", "pop gives back the value and also removes the key. If the key is missing, it gives the default and removes nothing.",
    V("A", "b", "z", "c"), slips=[("len(d)", "3"), ("len(d)", "2"), ("print(x", 'print("@A"')], wrong=["None 3", "None 2", "KeyError"])

out("frequency", 1, """
s = "@A"
d = {}
i = 0
while i < len(s):
    if s[i] in d:
        d[s[i]] = d[s[i]] + 1
    else:
        d[s[i]] = 1
    i = i + 1
print(d)
""", "Keep a tally on paper, one letter at a time.", "The first time a letter shows up it gets 1. Every time after that, its count goes up by 1.",
    V("A", "noon", "abba", "level"), slips=[("] = 1", "] = 0"), ("] + 1", "] + 2"), ("] + 1", "]")], watch="i d")
bug("frequency", 2, "This should count how many times each word appears.", """
def counts(words):
    d = {}
    i = 0
    while i < len(words):
        w = words[i]
        d[w] = d.get(w, 0) + 1
        i = i + 1
    return d
""", "d.get(w, 0) + 1", "d.get(w, 1) + 1", ('counts(["a", "b", "a"])', "{'a': 2, 'b': 1}"), "What should the count be after seeing a word once?",
    "A word nobody has seen yet has been seen 0 times. Starting from 1 makes every count one too high.")
order("frequency", 2, "counts(s) should give how many times each letter appears.", """
def counts(s):
    d = {}
    i = 0
    while i < len(s):
        if s[i] not in d:
            d[s[i]] = 0
        d[s[i]] = d[s[i]] + 1
        i = i + 1
""" + "    return d", ['counts("noon")', 'counts("")'], "You cannot add 1 to a key that does not exist yet.", "New letters start at 0. Then every letter, new or not, goes up by 1.", keep=2)

out("looping", 1, """
d = {"ana": @A, "leo": @B, "sam": @C}
z = ""
top = 0
for k in d:
    if d[k] > top:
        top = d[k]
        z = k
print(z, top)
""", "In this loop, is k a key or a value?", "Looping over a dictionary gives the keys. d[k] is the value. The > means a tie keeps the first one.",
    ({"A": 3, "B": 9, "C": 5}, {"A": 7, "B": 2, "C": 7}, {"A": 1, "B": 4, "C": 6}), slips=[("d[k] > top", "d[k] >= top"), ("        z = k\n", "    z = k\n"), ("print(z, top)", "print(top, z)")], wrong=["ana 3", "leo 2", "sam 5"], watch="k z top")
mc("looping", 1, 'd = {"a": 5, "b": 7}. What does 5 in d give?', "False", ["True", "a", "KeyError"], "What does in look through: the keys or the values?",
   "in checks the keys, and 5 is a value. To check values, use 5 in d.values().")
out("looping", 2, """
d = {"a": 1, "b": 2, "c": 1}
z = {}
for k, v in d.items():
    z[v] = k
print(z)
""", "The keys and values trade places. What if two values are the same?", "Values become keys. a and c both have value 1, so c replaces a.", slips=[("z[v] = k", "z[k] = v")], wrong=["{1: 'a', 2: 'b', 1: 'c'}", "{1: 'a', 2: 'b'}", "{1: ['a', 'c'], 2: 'b'}"])

out("sets", 1, """
nums = [@A]
print(len(nums), len(set(nums)))
""", "A set never keeps the same value twice.", "set() removes the repeats, so the second number is how many different values there are.",
    V("A", "4, 4, 2, 4", "1, 2, 3", "5, 5, 5, 5, 6"), slips=[("len(set(nums))", "len(nums)"), ("len(nums), len(set(nums))", "len(set(nums)), len(nums)"), ("len(set(nums))", "len(set(nums)) + 1")], wrong=["3 1", "3 2", "3 0"])
out("sets", 2, """
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(sorted(a @A b))
""", "& is both, | is either, - is only in the first, ^ is in exactly one.", "& keeps what both have, | keeps everything, - removes what b has, and ^ keeps what only one of them has.",
    V("A", "&", "-", "^", "|"), wrong=["[3, 4]", "[1, 2]", "[1, 2, 5]", "[1, 2, 3, 4, 5]"])
mc("sets", 1, "What does {} create?", "An empty dictionary", ["An empty set", "An empty list", "Nothing, it is a syntax error"], "Sets and dictionaries both use braces. Which one came first?",
   "Empty braces make a dictionary. For an empty set, write set().")

out("nested", 1, """
grid = [[1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]]
print(grid[@A][@B], len(grid[0]))
""", "First the row, then the column. Both start at 0.", "The first index picks the inner list and the second picks inside it.",
    ({"A": 1, "B": 2}, {"A": 2, "B": 0}, {"A": 0, "B": 1}), slips=[("grid[@A][@B]", "grid[@B][@A]"), ("grid[@A][@B]", "grid[@A - 1][@B - 1]"), ("grid[@A][@B], len(grid[0])", "grid[@A]")])
out("nested", 2, """
team = [
    {"name": "Ana", "tags": ["py", "go"]},
    {"name": "Leo", "tags": ["sql"]},
]
team[1]["tags"].append("@A")
print(team[1]["tags"][-1], len(team))
""", "Go one step at a time: which list grew?", "The new tag goes into Leo's list. The team list still has two people.",
    V("A", "css", "js"), slips=[("len(team)", "len(team[1][\"tags\"]) + 1"), ("[-1]", "[0]"), ("team[1][\"tags\"][-1]", "team[0][\"tags\"][-1]")])

out("loops", 1, """
z = 0
i = 0
while i < @A:
    j = 0
    while j < @B:
        z = z + 1
        j = j + 1
    i = i + 1
print(z)
""", "The inner loop runs completely for every turn of the outer one.", "The inner loop starts over each time, so the turns multiply.",
    ({"A": 3, "B": 4}, {"A": 5, "B": 2}, {"A": 4, "B": 4}), wrong=["7", "8", "9", "6"], watch="i z")
out("loops", 2, """
z = []
i = 0
while i < @A:
    j = i + 1
    while j < @A:
        z.append((i, j))
        j = j + 1
    i = i + 1
print(len(z))
""", "Write out the pairs for i = 0, then i = 1.", "j starts after i, so each pair is made once and nothing is paired with itself.",
    V("A", "3", "4", "5"), slips=[("j = i + 1", "j = 0"), ("j = i + 1", "j = i")], watch="i z")
bug("loops", 2, "This should add up every number in a grid.", """
def grid_sum(grid):
    z = 0
    r = 0
    while r < len(grid):
        c = 0
        while c < len(grid[r]):
            z = z + grid[r][c]
            c = c + 1
        r = r + 1
    return z
""", "while c < len(grid[r]):", "while c < len(grid):", ("grid_sum([[1, 2, 3], [4, 5, 6]])", "21"), "Try a grid with 2 rows and 3 columns.",
    "len(grid) is the number of rows. The inner loop walks across one row, so it needs len(grid[r]). The mistake hides whenever the grid is square.")

out("best", 1, """
nums = [@A]
z = float("inf")
at = -1
i = 0
while i < len(nums):
    if nums[i] < z:
        z = nums[i]
        at = i
    i = i + 1
print(z, at)
""", "Infinity loses to every number. What about a tie?", "The first number always beats infinity. With <, a tie does not replace the winner, so the first smallest stays.",
    V("A", "6, 2, 9, 2", "5, 7, 5", "8, 3, 4, 1"), slips=[("nums[i] < z", "nums[i] <= z"), ("at = i\n", "at = i + 1\n"), ("nums[i] < z", "nums[i] > z or z == float('inf')")], watch="i z at")
bug("best", 2, "This should return the largest number.", """
def largest(nums):
    z = float("-inf")
    i = 0
    while i < len(nums):
        if nums[i] > z:
            z = nums[i]
        i = i + 1
    return z
""", 'z = float("-inf")', "z = 0", ("largest([-5, -2, -9])", "-2"), "What if every number is negative?",
    "Starting at 0 means no negative number can ever win. Start at negative infinity, or at the first number.")

# ---------------------------------------------------------------- Unit 3
level("Stacks, queues and two pointers", "Unit 3", stack="Stacks", brackets="Matching brackets", queue="Queues", opposite="Pointers from both ends",
      same="Pointers in the same direction", swap="Swapping and unpacking", choose="Picking the right tool")

out("stack", 1, """
s = []
s.append(@A)
s.append(@B)
x = s.pop()
s.append(@C)
print(x, s)
""", "Last in, first out.", "pop takes the newest item. The older one stays at the bottom.",
    ({"A": 1, "B": 2, "C": 3}, {"A": 9, "B": 4, "C": 7}, {"A": 5, "B": 8, "C": 5}), slips=[("s.pop()", "s.pop(0)"), ("s.pop()", "s[-1]"), ("print(x, s)", "print(s.pop(), s)")])
out("stack", 2, """
s = ["a", "b", "c", "d"]
z = ""
while len(s) > @A:
    z = z + s.pop()
print(z, s)
""", "How many items are left when the loop stops?", "Items come off from the end, so they come out in reverse order. The loop stops while some are still there.",
    V("A", "1", "2"), slips=[("s.pop()", "s.pop(0)"), ("z + s.pop()", "s.pop() + z"), ("len(s) > @A", "len(s) >= @A")], watch="z s")

CHECK = """
def valid(t):
    s = []
    i = 0
    while i < len(t):
        if t[i] == "(":
            s.append("(")
        elif len(s) == 0:
            return False
        else:
            s.pop()
        i = i + 1
    return len(s) == 0
"""
out("brackets", 2, CHECK + """
print(valid("@A"))
""", "Follow the stack. Does it end empty, and is it ever popped while empty?", "An opening bracket is pushed and a closing one pops. It is valid only if nothing closes too early and nothing is left open.",
    V("A", "(()", "())(", "(())()"), wrong=["True", "False", "None", "It crashes"], watch="i s")
bug("brackets", 2, "This should be True only when every bracket is closed.", CHECK, "    return len(s) == 0", "    return True", ('valid("((")', "False"), "Try a string that opens but never closes.",
    "If something is still on the stack at the end, it was opened and never closed. So the answer depends on whether the stack is empty.")
out("brackets", 3, """
t = "@A"
d = 0
z = 0
i = 0
while i < len(t):
    if t[i] == "(":
        d = d + 1
    else:
        d = d - 1
    if d > z:
        z = d
    i = i + 1
print(z, d)
""", "d goes up and down. z only goes up.", "d is how many brackets are open right now. z remembers the deepest it ever got.",
    V("A", "(()())", "((()", "()()"), slips=[("d > z", "d >= 0"), ("print(z, d)", "print(d, z)"), ("print(z, d)", "print(len(t), d)")], wrong=["3 0", "1 1"], watch="i d z")

out("queue", 1, """
from collections import deque
q = deque([@A])
q.append(9)
x = q.popleft()
print(x, list(q))
""", "First in, first out.", "append joins the back of the line. popleft serves the front.",
    V("A", "3, 5", "1, 2, 4"), slips=[("popleft()", "pop()"), ("q.append(9)", "q.appendleft(9)"), ("x = q.popleft()", "x = q[0]")])
out("queue", 2, """
from collections import deque
q = deque(["a", "b", "c"])
i = 0
while i < @A:
    q.append(q.popleft())
    i = i + 1
print(list(q))
""", "What happens to the person at the front?", "Each turn moves the front to the back, like taking turns.",
    V("A", "1", "2", "4"), slips=[("q.append(q.popleft())", "q.appendleft(q.pop())"), ("q.append(q.popleft())", "q.popleft()")], wrong=["['a', 'b', 'c']", "['c', 'b', 'a']", "['b', 'c', 'a']"], watch="i q")
mc("queue", 2, "A list can act as a queue with pop(0). Why is deque better?", "pop(0) shifts every other item, so it is O(n)", ["pop(0) removes the item from the wrong end", "A list cannot hold more than 1,000 items", "deque keeps the items sorted"],
   "Think about what happens to the positions of everything else.", "After removing the first item, a list moves all the others down one place. popleft on a deque is O(1).")

out("opposite", 2, """
nums = [@A]
l = 0
r = len(nums) - 1
while l < r and nums[l] + nums[r] != @B:
    if nums[l] + nums[r] < @B:
        l = l + 1
    else:
        r = r - 1
print(l, r)
""", "Too small moves the left one. Too big moves the right one.", "The list is sorted, so moving l makes the sum bigger and moving r makes it smaller.",
    ({"A": "1, 3, 4, 6, 9", "B": 10}, {"A": "2, 5, 7, 8", "B": 12}, {"A": "1, 2, 5, 9, 12", "B": 14}), slips=[("print(l, r)", "print(nums[l], nums[r])"), ("print(l, r)", "print(r, l)"), ("print(l, r)", "print(l + 1, r + 1)")], watch="l r")
order("opposite", 2, "is_pal(s) should be True if the word reads the same backwards.", """
def is_pal(s):
    l, r = 0, len(s) - 1
    while l < r:
        if s[l] != s[r]:
            return False
        l = l + 1
        r = r - 1
    return True
""", ['is_pal("level")', 'is_pal("noon")', 'is_pal("nope")', 'is_pal("abca")'], "Compare first, then move.", "Compare the two ends, then step both inward. One mismatch settles it. True has to wait until the pointers meet.")
mc("opposite", 1, "When should this loop stop: one pointer starts at the left, one at the right, and both move inward?", "When l is no longer less than r", ["When l reaches len(nums)", "When r is less than 0", "After exactly len(nums) turns"],
   "When have they covered everything between them?", "Once they meet or cross, every pair has been handled. That is why the loop is while l < r.")

out("same", 3, """
a = [@A]
b = [@B]
i = 0
j = 0
z = []
while i < len(a) and j < len(b):
    if a[i] < b[j]:
        z.append(a[i])
        i = i + 1
    else:
        z.append(b[j])
        j = j + 1
print(z)
""", "When exactly does the loop stop?", "It stops as soon as one list runs out, so whatever is left in the other list is missing. A full merge still has to add the leftovers.",
    ({"A": "1, 4, 6", "B": "2, 3"}, {"A": "5, 7", "B": "1, 6, 9"}, {"A": "1, 2", "B": "3, 4"}), slips=[("while i < len(a) and j < len(b):\n    if a[i] < b[j]:", "while i < len(a) or j < len(b):\n    if j >= len(b) or (i < len(a) and a[i] < b[j]):"), ("a[i] < b[j]", "a[i] > b[j]")], wrong=["[@A, @B]"], watch="i j z")
out("same", 3, """
nums = [@A]
w = 1
r = 1
while r < len(nums):
    if nums[r] != nums[r - 1]:
        nums[w] = nums[r]
        w = w + 1
    r = r + 1
print(w, nums[:w])
""", "r reads every item. w only moves when something new is written.", "The list is sorted, so repeats sit together. w marks where the next new value goes, and it ends up as the number of different values.",
    V("A", "1, 1, 2, 2, 3", "4, 4, 4", "2, 5, 5, 8"), slips=[("print(w, nums[:w])", "print(r, nums[:r])"), ("print(w, nums[:w])", "print(w - 1, nums[:w - 1])"), ("!= nums[r - 1]", "== nums[r - 1]")], watch="r w nums")

out("swap", 1, """
a, b = @A, @B
a, b = b, a + b
print(a, b)
""", "The whole right side is worked out before anything is assigned.", "Both new values use the old a and b. Then they are assigned together.",
    ({"A": 3, "B": 5}, {"A": 10, "B": 1}, {"A": 2, "B": 2}), slips=[("a, b = b, a + b", "a = b\nb = a + b"), ("a, b = b, a + b", "a, b = b, a"), ("a, b = b, a + b", "a, b = a + b, b")])
out("swap", 2, """
nums = [@A]
nums[0] = nums[2]
nums[2] = nums[0]
print(nums)
""", "Is the old first number saved anywhere?", "The first line overwrites nums[0], so its old value is gone and both places end up the same. Use a temp variable to swap.",
    V("A", "1, 2, 3", "7, 0, 4"), slips=[("nums[0] = nums[2]\nnums[2] = nums[0]", "nums[0], nums[2] = nums[2], nums[0]"), ("nums[0] = nums[2]\n", ""), ("nums[0] = nums[2]\n", "nums[0] = 2\n")], wrong=["[@A]"])

order("same", 2, "move_zeros(nums) should move every 0 to the end and keep the other numbers in order.", """
def move_zeros(nums):
    w, r = 0, 0
    while r < len(nums):
        if nums[r] != 0:
            nums[w], nums[r] = nums[r], nums[w]
            w = w + 1
        r = r + 1
    return nums
""", ["move_zeros([0, 1, 0, 3, 12])", "move_zeros([4, 0])", "move_zeros([0, 0, 7])"], "r looks at every number. When should w move?", "r moves every turn. w moves only after a number that is not 0 was placed, so it always marks the next free spot.", keep=2)

mc("choose", 1, "You are building an undo button. Each press reverses the most recent change. What do you use?", "A stack", ["A queue", "A set", "Two pointers"], "Which change goes first: the newest or the oldest?", "Undo needs the newest change first. That is last in, first out, which is a stack.")
mc("choose", 1, "Print jobs must come out in the order they were sent. What do you use?", "A queue", ["A stack", "A set", "Two pointers"], "Think of a line at a store.", "First in, first out is a queue.")
mc("choose", 2, "The list is sorted and you need two numbers that add up to a target, using no extra memory. What do you use?", "Two pointers from both ends", ["A stack of the numbers so far", "A queue of the numbers so far", "Two nested loops"], "Sorted is the clue.", "In a sorted list, you know which end to move after each comparison. It takes one pass, O(n), and two variables.")
mc("choose", 2, "You need to know whether a list has any repeated value, as fast as possible. What do you use?", "A set of values already seen", ["Nested loops over every pair", "A stack of values already seen", "A queue"], "Which one can tell you right away whether something is in it?", "Checking a set is O(1) on average, so one pass is enough. Nested loops would be O(n²).")

# ---------------------------------------------------------------- Unit 4
level("Time and space (Big O)", "Unit 4", single="One loop", sequence="Loops one after another", nestedo="Loops inside loops", halving="Cutting in half",
      builtins="What built-ins really cost", space="Extra memory", simplify="Simplifying and comparing")

bigo("single", 1, """
def f(nums):
    z = 0
    i = 0
    while i < len(nums):
        z = z + nums[i]
        i = i + 2
    return z
""", "O(n)", "If the list is twice as long, how many more turns are there?", "It does n / 2 turns. Doubling the list still doubles the work, and Big O drops the 1/2. So it is O(n).")
bigo("single", 2, """
def f(nums):
    z = 0
    i = 0
    while i < 100 and i < len(nums):
        z = z + nums[i]
        i = i + 1
    return z
""", "O(1)", "What is the most turns it can ever do?", "It never does more than 100 turns, even with a million items. A fixed limit is O(1).")
bigo("single", 1, """
def f(nums):
    if len(nums) == 0:
        return None
    return nums[0] + nums[-1]
""", "O(1)", "Does it matter how long the list is?", "It reads two positions and never loops. Reading by index and len() are both O(1).")
out("single", 1, """
def f(n):
    turns = 0
    i = 0
    while i < n:
        turns = turns + 1
        i = i + @B
    return turns

print(f(@A))
""", "Count the values of i, starting from 0.", "i goes up by @B each time while it is below @A. That takes n / @B turns, rounded up.", ({"A": 20, "B": 5}, {"A": 12, "B": 3}, {"A": 10, "B": 4}), slips=[("i < n", "i <= n"), ("i = 0", "i = @B")], wrong=["@A"], watch="i turns")

bigo("sequence", 1, """
def f(nums):
    for x in nums:
        x + 1
    for x in nums:
        x + 2
""", "O(n)", "Do you add the loops or multiply them?", "One after the other means add: n + n = 2n. Big O drops the 2, so it is O(n).")
bigo("sequence", 2, """
def f(nums):
    for x in nums:
        x + 1
    for a in nums:
        for b in nums:
            a + b
""", "O(n²)", "Work out each part, then keep the biggest.", "The first loop is n and the second part is n². n + n² simplifies to O(n²), because the bigger term takes over.")
mc("sequence", 2, "A function loops once over list a, then once over list b. The lists can be different lengths. What is the time?", "O(a + b)", ["O(a × b)", "O(n²)", "O(1)"], "One after the other, or one inside the other?",
   "The loops run one after another, so the times are added. They get separate letters because one list can be much longer.")

bigo("nestedo", 1, """
def f(nums):
    z = 0
    for a in nums:
        for b in nums:
            z = z + a * b
    return z
""", "O(n²)", "How many times does the inside line run?", "For each of the n items, the inner loop does n more turns. That is n × n.")
bigo("nestedo", 2, """
def f(nums):
    z = 0
    for a in nums:
        for k in range(5):
            z = z + a * k
    return z
""", "O(n)", "Does the inner loop get longer when the list does?", "The inner loop always does 5 turns, so the total is 5n. That is O(n). Two loops do not always mean n².")
bigo("nestedo", 2, """
def f(nums):
    z = 0
    i = 0
    while i < len(nums):
        j = i + 1
        while j < len(nums):
            z = z + nums[i] * nums[j]
            j = j + 1
        i = i + 1
    return z
""", "O(n²)", "Add up the inner turns: n - 1, then n - 2, and so on.", "The total is n(n - 1) / 2, about half of n². Big O drops the half, so it is still O(n²).")
out("nestedo", 2, """
def f(n):
    turns = 0
    i = 0
    while i < n:
        j = 0
        while j < i:
            turns = turns + 1
            j = j + 1
        i = i + 1
    return turns

print(f(@A))
""", "How many inner turns are there when i is 0? When i is 1?", "The inner loop does i turns, so the total is 0 + 1 + 2 and so on up to n - 1.", V("A", "4", "5", "6"), slips=[("j < i", "j < n"), ("j < i", "j <= i")], watch="i turns")

bigo("halving", 1, """
def f(n):
    z = 0
    while n > 1:
        n = n // 2
        z = z + 1
    return z
""", "O(log n)", "If n doubles, how many more turns are there?", "Each turn throws away half. Doubling n adds just one more turn, and that is O(log n).", make="n")
bigo("halving", 3, """
def f(nums):
    z = 0
    for x in nums:
        n = len(nums)
        while n > 1:
            n = n // 2
            z = z + 1
    return z
""", "O(n log n)", "One loop is inside the other, so multiply.", "The outer loop does n turns. The inner loop halves, so it does log n turns. Together that is n × log n.")
out("halving", 1, """
n = @A
z = 0
while n > 1:
    n = n // 2
    z = z + 1
print(z)
""", "Write down n each time: half, half again.", "It counts how many times n can be cut in half before reaching 1. That number is log n, base 2.", V("A", "16", "64", "20"), slips=[("n > 1", "n > 0"), ("n > 1", "n > 2")], wrong=["8", "10"], watch="n z")

bigo("builtins", 2, """
def f(nums, wanted):
    z = 0
    for w in wanted:
        if w in nums:
            z = z + 1
    return z
""", "O(n²)", "How does Python check whether something is in a list?", "in on a list looks at the items one by one, so it is O(n). Done n times, that is O(n²). Both lists have n items here.", hidden=True)
bigo("builtins", 2, """
def f(nums, wanted):
    seen = set(nums)
    z = 0
    for w in wanted:
        if w in seen:
            z = z + 1
    return z
""", "O(n)", "What changed is where it looks.", "Making the set is O(n). After that, each check is O(1) on average, so the whole thing is O(n). Both lists have n items here.", hidden=True)
bigo("builtins", 2, """
def f(nums):
    nums.sort()
    z = 0
    for x in nums:
        z = z + x
    return z
""", "O(n log n)", "Which line is the slowest?", "Sorting is O(n log n) and the loop is O(n). The slower one decides.", hidden=True)
bigo("builtins", 3, """
def f(nums):
    z = []
    for x in nums:
        z.insert(0, x)
    return z
""", "O(n²)", "What has to move when something goes in at the front?", "insert(0, x) shifts every item already in the list, so it is O(n). Doing that n times is O(n²). append would be O(1).", hidden=True)

bigo("space", 1, """
def f(nums):
    z = 0
    for x in nums:
        z = z + x
    return z
""", "O(1)", "Count what the function creates. The input does not count.", "It only makes a couple of single values, however long the list is.", space=True)
bigo("space", 1, """
def f(nums):
    z = []
    for x in nums:
        z.append(x * 2)
    return z
""", "O(n)", "How long is z at the end?", "The new list ends up as long as the input.", space=True)
bigo("space", 2, """
def f(nums):
    z = []
    for a in nums:
        for b in nums:
            z.append((a, b))
    return z
""", "O(n²)", "How many items are in z at the end?", "It stores every pair, and there are n × n of them.", space=True)
bigo("space", 2, """
def f(nums):
    l = 0
    r = len(nums) - 1
    while l < r:
        t = nums[l]
        nums[l] = nums[r]
        nums[r] = t
        l = l + 1
        r = r - 1
""", "O(1)", "Does it build a new list?", "It reverses the list in place with three variables. The time is O(n), but the extra memory stays the same.", space=True)

mc("simplify", 1, "Simplify O(3n² + 5n + 100).", "O(n²)", ["O(3n²)", "O(n² + n)", "O(n³)"], "Drop the numbers in front and keep the fastest-growing part.", "For large n, n² is far bigger than everything else, and constants are dropped.")
mc("simplify", 2, "An O(n²) function takes 1 second for 1,000 items. About how long for 2,000 items?", "4 seconds", ["2 seconds", "8 seconds", "1 second"], "n doubled. What happens to n × n?", "Twice the items means 2 × 2 = 4 times the work.")
mc("simplify", 2, "Which list goes from fastest to slowest?", "O(1), O(log n), O(n), O(n log n), O(n²)", ["O(1), O(n), O(log n), O(n²), O(n log n)", "O(log n), O(1), O(n), O(n log n), O(n²)", "O(1), O(log n), O(n log n), O(n), O(n²)"],
   "Try n = 1,000. log n is about 10.", "For n = 1,000 that is about 1, 10, 1,000, 10,000 and 1,000,000.")
mc("simplify", 1, "Big O usually describes which case?", "The worst case", ["The best case", "The fastest computer", "The smallest input"], "Which one is a promise you can count on?", "The worst case tells you it will never be slower than that, whatever the input is.")

# ---------------------------------------------------------------- Unit 5
NODE = """
class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

def make(vals):
    head = None
    for v in reversed(vals):
        head = Node(v, head)
    return head

def vals(cur):
    z = []
    while cur and len(z) < 20:
        z.append(cur.val)
        cur = cur.next
    return z
"""
chain = lambda **v: "head: " + " → ".join(str(v["L"]).split(", ")) if v.get("L") else "head: None"  # noqa: E731

level("Classes and linked lists", "Unit 5", init="Classes and __init__", methods="Methods and self", refs="Two names, one object", links="Linking nodes",
      walk="Walking a list", building="Building a list", empty="Empty lists and the ends")

out("init", 1, """
class Cup:
    def __init__(self, size, fill=0):
        self.size = size
        self.fill = fill

c = Cup(@A)
print(c.size - c.fill)
""", "Match each argument to a parameter. self is filled in for you.", "The first argument is size. fill is the second one, or 0 when it is left out.", V("A", "12, 5", "8", "10, 10"), slips=[("size - c.fill", "size"), ("c.size - c.fill", "c.fill"), ("c.size - c.fill", "c.size + c.fill")], wrong=["TypeError", "0"])
bug("init", 1, "Printing the price of a new Snack should show 3.", """
class Snack:
    def __init__(self, name, price):
        self.name = name
        self.price = price
""", "        self.price = price", "        price = price", ('Snack("chips", 3).price', "3"), "Which lines store something on the object?",
    "Without self, the value goes into a local variable that disappears when __init__ ends. The object never gets a price.")

out("methods", 1, """
class Counter:
    def __init__(self):
        self.n = 0
    def tap(self, k):
        self.n = self.n + k

a = Counter()
b = Counter()
a.tap(@A)
b.tap(@B)
a.tap(@B)
print(a.n, b.n)
""", "Do a and b share the same n?", "Each object has its own n. A tap on a does not change b.", ({"A": 2, "B": 5}, {"A": 1, "B": 3}, {"A": 4, "B": 0}), slips=[("a.tap(@B)\n", ""), ("b = Counter()", "b = a"), ("print(a.n, b.n)", "print(b.n, a.n)")])
mc("methods", 1, "You call dog.speak(3). The method is defined as def speak(self, times). What are self and times?", "self is dog, times is 3", ["self is 3, times is missing", "self is the class Dog, times is 3", "It crashes: one argument is missing"],
   "Which part of the call comes before the dot?", "Python passes the object before the dot as self. The arguments you write start with the second parameter.")

out("refs", 2, """
a = Node(1)
b = a
b.val = @A
a = Node(3)
print(a.val, b.val)
""", "Draw the objects and move the arrows.", "b = a makes both names point to the first node. Then a moves to a new node, but b still points to the old one.", V("A", "7", "9"), slips=[("b = a", "b = Node(1)"), ("a = Node(3)", "a.val = 3"), ("a = Node(3)\n", "")], pre=NODE)
out("refs", 3, """
a = Node(@A)
b = Node(@A)
c = a
print(a == b, a == c)
""", "Do == and equal values mean the same thing for objects?", "a and b are two separate nodes that happen to hold the same value. Without a special method, == checks whether they are the same object.", V("A", "4"), wrong=["True True", "False False", "True False"], pre=NODE)

out("links", 1, """
a = Node(@A)
b = Node(@B)
c = Node(@C)
a.next = b
b.next = c
print(a.next.next.val, c.next)
""", "Follow one arrow for each .next.", "a.next is b and b.next is c. Nothing was linked after c, so c.next is None.", ({"A": 1, "B": 2, "C": 3}, {"A": 5, "B": 9, "C": 4}), slips=[("a.next.next.val", "a.next.val"), ("a.next.next.val", "a.val")], wrong=["AttributeError", "None None"], pre=NODE)
out("links", 2, """
head.next = head.next.next
print(vals(head))
""", "Which node does nobody point to any more?", "head now points past the second node. Nothing leads to it any more, so it is out of the list.", V("L", "1, 2, 3, 4", "7, 5, 7", "9, 8"), slips=[("head.next = head.next.next", "head = head.next"), ("head.next = head.next.next", "head.next = None"), ("head.next = head.next.next\n", "")], pre=NODE + "\nhead = make([@L])", figure=chain, q="vals(head) lists the values. What does this print?")

out("walk", 1, """
cur = head
z = 0
while cur:
    z = z + cur.val
    cur = cur.next
print(z)
""", "The loop runs once for each node.", "cur visits every node and stops when it becomes None after the last one.", V("L", "2, 5, 1", "4, 4, 4, 1", "10"), slips=[("while cur:", "while cur.next:"), ("+ cur.val", "+ 1"), ("cur = head\n", "cur = head.next\n")], pre=NODE + "\nhead = make([@L])", figure=chain, watch="cur z")
out("walk", 2, """
cur = head
z = []
while cur.next:
    z.append(cur.val)
    cur = cur.next
print(z, cur.val)
""", "This one checks cur.next. Where does it stop?", "It stops while standing on the last node, so that value never goes into z. Use this version when you need the last node itself.", V("L", "3, 6, 9", "1, 2, 3, 4", "5, 5"), slips=[("z.append(cur.val)\n    cur = cur.next", "cur = cur.next\n    z.append(cur.val)"), ("print(z, cur.val)", "print(z + [cur.val], cur.val)"), ("print(z, cur.val)", "print(z, cur.next)")], pre=NODE + "\nhead = make([@L])", figure=chain, watch="cur z")
order("walk", 1, "length(head) should count the nodes.", """
def length(head):
    cur = head
    z = 0
    while cur:
        z = z + 1
        cur = cur.next
    return z
""", ["length(make([4, 5, 6]))", "length(None)"], "What has to be ready before the loop?", "Start at the head with a count of 0. Each turn counts one node and moves on. An empty list skips the loop and gives 0.", pre=NODE)

out("building", 2, """
nums = [@A]
head = None
i = 0
while i < len(nums):
    head = Node(nums[i], head)
    i = i + 1
print(vals(head))
""", "Does each new node go to the front or the back?", "Every new node points to the old head and becomes the head. So the list comes out backwards.", V("A", "1, 2, 3", "4, 8, 6, 2"), slips=[("i = 0\n", "nums = nums[::-1]\ni = 0\n"), ("Node(nums[i], head)", "Node(nums[i])"), ("i = 0\n", "i = 1\n")], pre=NODE, watch="i head", q="Node(val, next) makes a node, and vals lists the values. What does this print?")
order("building", 3, "to_list(nums) should build the nodes in the same order and return the first one. nums is not empty.", """
def to_list(nums):
    head = Node(nums[0])
    cur = head
    i = 1
    while i < len(nums):
        cur.next = Node(nums[i])
        cur = cur.next
        i = i + 1
""" + "    return head", ["vals(to_list([1, 2, 3]))", "vals(to_list([5]))"], "You need two names: one that stays at the start and one that moves.", "head never moves, so you can return it. cur always stands on the last node, links the new one and then steps onto it.", pre=NODE, keep=2)

bug("empty", 1, "This should return the last value, or None for an empty list.", """
def last(head):
    if head is None:
        return None
    cur = head
    while cur.next:
        cur = cur.next
    return cur.val
""", "    if head is None:", "    if head.next is None:", ("last(make([4]))", "4"), "Try a list with exactly one node.", "The guard is meant for an empty list. Checking head.next treats a one-node list as empty, and it crashes when head is None.", pre=NODE)
mc("empty", 1, "head is None. What happens at head.val?", "AttributeError: None has no val", ["It gives None, because head is None", "It gives 0", "It gives an empty string"], "None is a value, but does it have a .val?", "None has no attributes like val or next. That is why linked list functions usually start by checking for an empty list.")
out("empty", 2, """
def add_first(head, x):
    head = Node(x, head)

add_first(head, 9)
print(vals(head))
""", "Which head does the function change?", "Inside the function, head is a local name. The new node is lost because it is never returned. Write return head and use head = add_first(head, 9).", V("L", "1, 2", "5"), slips=[("    head = Node(x, head)\n\nadd_first(head, 9)", "    return Node(x, head)\n\nhead = add_first(head, 9)"), ("add_first(head, 9)\nprint(vals(head))", "print(vals(head) + [9])"), ("print(vals(head))", "print([9])")], pre=NODE + "\nhead = make([@L])", figure=chain, q="Node(val, next) makes a node, and vals lists the values. What does this print?")

# ---------------------------------------------------------------- Unit 6
level("Linked list techniques", "Unit 6", stop="Break and chained assignment", passes="More than one pass", temp="Temporary head", delete="Removing nodes",
      middle="Slow and fast pointers", cycle="Finding a cycle", reverse="Reversing a list")

out("stop", 1, """
nums = [@A]
z = 0
i = 0
while i < len(nums):
    if nums[i] < 0:
        break
    z = z + nums[i]
    i = i + 1
print(z, i)
""", "What happens to the rest of the list after break?", "break leaves the loop right away. The negative number and everything after it are never added.", V("A", "4, 3, -1, 8", "2, 2, 2", "-5, 1, 1"), slips=[("        break\n", "        nums[i] = 0\n"), ("print(z, i)", "print(z, i + 1)"), ("print(z, i)", "print(z - 1, i)")], watch="i z")
out("stop", 2, """
a = b = @A
a = a + 1
c = d = []
c.append(1)
print(a, b, d)
""", "Numbers and lists behave differently here.", "a = a + 1 makes a new number, so b keeps the old one. c and d are the same list, so the 1 shows up in both.", V("A", "0", "5"), slips=[("c = d = []", "c = []\nd = []"), ("a = a + 1", "a = b = a + 1"), ("a = a + 1\nc = d = []", "a = b = a + 1\nc = []\nd = []")])

out("passes", 2, """
n = 0
cur = head
while cur:
    n = n + 1
    cur = cur.next
i = 0
cur = head
while i < n - @K:
    cur = cur.next
    i = i + 1
print(cur.val)
""", "The first pass counts. Where does the second one stop?", "n - @K steps from the head lands on the node that is number @K from the end.", ({"L": "5, 6, 7, 8", "K": 2}, {"L": "1, 3, 5, 7, 9", "K": 1}, {"L": "4, 2, 8", "K": 3}), slips=[("i < n - @K", "i < @K - 1"), ("i < n - @K", "i < @K"), ("i < n - @K", "i < n - @K - 1")], pre=NODE + "\nhead = make([@L])", figure=chain)
mc("passes", 1, "A function walks a linked list of n nodes three times, one pass after another. What is the time?", "O(n)", ["O(n³)", "O(3ⁿ)", "O(n²)"], "One after another means add.", "n + n + n = 3n, and Big O drops the 3. Going over the list again is not expensive.")

mc("temp", 2, "Why add a temporary node in front of the head before deleting nodes?", "Then the real head has a node before it, like every other node", ["The list gets shorter, so the loop finishes one step sooner", "The search turns into O(1) time", "Python can only use .next on a node that was made by hand"], "Which node is the special case without it?",
   "To delete a node, you change the one before it. The head has none, unless you add a temporary one. At the end, return temp.next.")
out("temp", 3, """
temp = Node(0, head)
prev = temp
while prev.next:
    if prev.next.val == @X:
        prev.next = prev.next.next
    else:
        prev = prev.next
print(vals(temp.next))
""", "After removing a node, does prev move?", "prev only moves when the next node is kept. That is how two matches in a row are both removed, even at the front.", ({"L": "3, 3, 1, 3, 2", "X": 3}, {"L": "1, 7, 7, 4", "X": 7}, {"L": "5, 5", "X": 5}), slips=[("print(vals(temp.next))", "print(vals(temp))"), ("        prev.next = prev.next.next\n    else:\n        prev = prev.next", "        prev.next = prev.next.next\n    prev = prev.next or prev"), ("== @X", "!= @X")], pre=NODE + "\nhead = make([@L])", figure=chain, watch="prev", q="Node(val, next) makes a node, and vals lists the values. What does this print?")

bug("delete", 2, "This should remove the first node with value x and return the head. Node(val, next) makes a node.", """
def remove(head, x):
    temp = Node(0, head)
    prev = temp
    cur = head
    while cur:
        if cur.val == x:
            prev.next = cur.next
            break
        prev = cur
        cur = cur.next
    return temp.next
""", "            prev.next = cur.next", "            cur = cur.next", ("vals(remove(make([1, 2, 3]), 2))", "[1, 3]"), "Which arrow has to change for a node to leave the list?",
    "Moving cur only changes where you are standing. The list changes when prev.next skips over the node.", pre=NODE)
out("delete", 2, """
prev = None
cur = head
while cur and cur.val != @X:
    prev = cur
    cur = cur.next
if cur and prev:
    prev.next = cur.next
print(vals(head))
""", "What is prev if the match is the first node?", "The node after prev is skipped. If the match is the head, prev is still None and nothing is removed. That is the case a temporary head fixes.", ({"L": "4, 6, 8", "X": 6}, {"L": "4, 6, 8", "X": 4}, {"L": "2, 9, 9, 1", "X": 9}), slips=[("prev.next = cur.next", "prev.next = None"), ("if cur and prev:\n    prev.next = cur.next", "head = head.next"), ("if cur and prev:\n    prev.next = cur.next\n", "")], wrong=["[8]", "[4]", "[6]"], pre=NODE + "\nhead = make([@L])", figure=chain, watch="prev cur", q="vals lists the values. What does this print?")

out("middle", 2, """
slow = head
fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
print(slow.val)
""", "Move both on paper: one step and two steps.", "When fast runs out of list, slow is halfway. With an even number of nodes, it lands on the second of the two middle ones.", V("L", "1, 2, 3, 4, 5", "1, 2, 3, 4", "8, 6"), slips=[("while fast and fast.next:", "while fast.next and fast.next.next:"), ("print(slow.val)", "print(head.val)")], wrong=["5", "2", "4", "1", "3"], pre=NODE + "\nhead = make([@L])", figure=chain, watch="slow fast")
bug("middle", 2, "This should return the middle value.", """
def middle(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow.val
""", "    while fast and fast.next:", "    while fast.next:", ("middle(make([1, 2, 3, 4]))", "3"), "Try it with 4 nodes. What is fast after two turns?", "With an even number of nodes, fast becomes None, and None.next crashes. Check fast first, then fast.next.", pre=NODE)

order("middle", 2, "middle(head) should return the middle value.", """
def middle(head):
    slow, fast = head, head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow.val
""", ["middle(make([1, 2, 3]))", "middle(make([1, 2, 3, 4]))", "middle(make([5]))"], "What has to be true before fast can take two steps?", "Both start at the head. While fast can take two steps, slow takes one. When fast runs out, slow is in the middle.", pre=NODE)

out("cycle", 2, """
slow = fast = head
z = False
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
    if slow == fast:
        z = True
        break
print(z, slow.val)
""", "Write down where slow and fast stand after each turn.", "@W", ({"L": "1, 2, 3, 4", "T": 1, "W": "The last node points back to 2, so fast goes around and lands on slow. They only meet if there is a cycle."}, {"L": "1, 2, 3", "T": 0, "W": "The last node points back to 1, so fast goes around and lands on slow. They only meet if there is a cycle."}, {"L": "1, 2, 3, 4", "T": -1, "W": "The list ends, so fast reaches the end and they never meet."}),
    wrong=["True 1", "False 3", "True 2", "False 1", "True 3", "True 4"], pre=NODE + "\nhead = make([@L])\nif @T >= 0:\n    ns = []\n    c = head\n    while c:\n        ns.append(c)\n        c = c.next\n    ns[-1].next = ns[@T]", figure=lambda L, T, **_: "head: " + " → ".join(L.split(", ")) + (f"\nand the last node points back to {L.split(', ')[T]}" if T >= 0 else ""), watch="slow fast")
mc("cycle", 2, "How can you find a cycle in a linked list with O(1) extra memory?", "Slow and fast pointers", ["A set of visited nodes", "A second linked list", "Sorting the nodes"], "Three of these need more memory or cannot work on nodes.", "A set works too, but it stores up to n nodes. Two pointers only need two variables.")

REV = """
def reverse(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev
"""
order("reverse", 3, "reverse(head) should turn every arrow around and return the new head.", REV, ["vals(reverse(make([1, 2, 3])))", "reverse(None)"], "Before you turn an arrow around, save where it was pointing.",
      "Save the next node, turn the arrow back, then move prev and cur forward. At the end cur is None and prev stands on the new head.", pre=NODE, keep=2)
out("reverse", 3, """
prev = None
cur = head
i = 0
while cur and i < @K:
    nxt = cur.next
    cur.next = prev
    prev = cur
    cur = nxt
    i = i + 1
print(vals(prev), vals(cur))
""", "Draw the arrows after each turn.", "prev holds the part already turned around. cur holds the part that is still waiting.", ({"L": "1, 2, 3, 4", "K": 2}, {"L": "1, 2, 3", "K": 1}, {"L": "5, 6, 7", "K": 3}), slips=[("print(vals(prev), vals(cur))", "print(vals(cur), vals(prev))"), ("print(vals(prev), vals(cur))", "print(vals(prev)[::-1], vals(cur))"), ("i < @K", "i < @K - 1"), ("i < @K", "i < @K + 1")], pre=NODE + "\nhead = make([@L])", figure=chain, watch="prev cur", q="vals lists the values. What does this print?")
