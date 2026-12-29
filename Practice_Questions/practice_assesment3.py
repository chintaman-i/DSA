# ============================================================
#                  DSA PRACTICAL REVISION
# ============================================================
#
# TOPICS:
# 1. Linear Search
# 2. Binary Search
# 3. Bubble Sort
# 4. Merge Sort
# 5. Quick Sort
# 6. AVL Tree
# 7. Graphs - Concepts, Matrix, List, BFS, DFS
#
# ============================================================
# 1. LINEAR SEARCH
# ============================================================

arr = [10, 20, 30, 40, 50]
key = 30

for i in range(len(arr)):
    if arr[i] == key:
        print("Element found at index", i)
        break
else:
    print("Element not found")


# ============================================================
# 2. BINARY SEARCH
# ============================================================
# IMPORTANT: Array must be sorted.

def binary_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    return -1


num = int(input('Enter number of elements:'))
arr = []

for i in range(num):
    val = int(input('Enter element in sorted order:'))
    arr.append(val)

key = 4
result = binary_search(arr, key)

print(
    f"Element is present at index {result}"
    if result != -1
    else "Element is not present in array"
)


# ============================================================
# 3. BUBBLE SORT
# ============================================================

arr = [28, 17, 44, 5, 10, 81, 11]

n = len(arr)

for i in range(n):
    for j in range(n - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]

print("Sorted:", arr)


# ============================================================
# 4. MERGE SORT
# ============================================================

arr = [28, 17, 44, 5, 10, 81, 11]

def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    return merge(left_half, right_half)


def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


print(merge_sort(arr))


# ============================================================
# 5. QUICK SORT
# ============================================================

def quick_sort(arr, low, high):
    if low >= high:
        return

    pivot = arr[low]
    i = low + 1
    j = high

    while i <= j:

        while i <= j and arr[i] <= pivot:
            i = i + 1

        while i <= j and arr[j] > pivot:
            j = j - 1

        if i <= j:
            arr[i], arr[j] = arr[j], arr[i]
        else:
            break

    arr[low], arr[j] = arr[j], arr[low]

    quick_sort(arr, low, j - 1)
    quick_sort(arr, j + 1, high)


arr = []

num = int(input('Enter number of elements:'))

for i in range(num):
    val = int(input('Enter element: '))
    arr.append(val)

quick_sort(arr, 0, len(arr) - 1)

print('Sorted:', arr)


# ============================================================
# 6. AVL TREE - THEORY
# ============================================================

# AVL Tree:
# AVL is a self-balancing Binary Search Tree.
#
# Balance Factor (BF):
# BF = Height of Left Subtree - Height of Right Subtree
#
# Valid Balance Factors:
# -1, 0, +1
#
# If BF becomes less than -1 or greater than +1,
# rotation is required.
#
# FOUR TYPES OF ROTATIONS:
#
# 1. LL (Left Left):
#    Apply RIGHT ROTATION.
#
# 2. RR (Right Right):
#    Apply LEFT ROTATION.
#
# 3. LR (Left Right):
#    First LEFT ROTATION on left child,
#    then RIGHT ROTATION on unbalanced node.
#
# 4. RL (Right Left):
#    First RIGHT ROTATION on right child,
#    then LEFT ROTATION on unbalanced node.
#
# AVL INSERTION:
# 1. Insert the node like a normal BST.
# 2. Calculate balance factors.
# 3. Find the first unbalanced ancestor.
# 4. Identify LL, RR, LR or RL case.
# 5. Apply the required rotation.
#
# BST RULE:
# Smaller values go to the LEFT.
# Greater values go to the RIGHT.
#
# Example insertion:
# 40, 20, 60, 10, 30, 25, 70, 80
#
# Final AVL Tree:
#
#           30
#          /  \
#         20   60
#        / \   / \
#       10 25 40 70
#                   \
#                    80
#
# ============================================================
# 7. GRAPHS - THEORY
# ============================================================

# GRAPH:
# A graph is a collection of vertices (nodes)
# and edges (connections).
#
# Vertex = Node
# Edge = Connection between two vertices
#
# TYPES OF GRAPHS:
#
# 1. DIRECTED GRAPH:
#    Edges have directions.
#    Example: A -> B
#    A -> B does not mean B -> A.
#
# 2. UNDIRECTED GRAPH:
#    Edges have no direction.
#    Example: A -- B
#    Connection works both ways.
#
# ============================================================
# GRAPH EXAMPLE
# ============================================================
#
# Vertices: A, B, C, D, E, F, G, H
#
# Edges:
# A-B, A-C, A-D
# B-E, B-F
# C-G
# D-G
# E-H
#
# Diagram:
#
#           A
#         / | \
#        B  C  D
#       / \  \ /
#      E   F  G
#      |
#      H
#
# ============================================================
# ADJACENCY LIST
# ============================================================
#
# A -> B, C, D
# B -> A, E, F
# C -> A, G
# D -> A, G
# E -> B, H
# F -> B
# G -> C, D
# H -> E
#
# Each vertex stores its directly connected neighbours.
#
# For an undirected graph, each edge appears in both
# vertices' neighbour lists.
#
# ============================================================
# ADJACENCY MATRIX
# ============================================================
#
# Rows and columns: A B C D E F G H
#
#     A B C D E F G H
# A   0 1 1 1 0 0 0 0
# B   1 0 0 0 1 1 0 0
# C   1 0 0 0 0 0 1 0
# D   1 0 0 0 0 0 1 0
# E   0 1 0 0 0 0 0 1
# F   0 1 0 0 0 0 0 0
# G   0 0 1 1 0 0 0 0
# H   0 0 0 0 1 0 0 0
#
# 1 = Edge exists
# 0 = No edge
#
# In an undirected graph, the matrix is symmetric.
#
# ============================================================
# BFS - BREADTH FIRST SEARCH
# ============================================================
#
# BFS visits nodes level by level.
#
# Uses QUEUE (FIFO).
# FIFO = First In, First Out.
#
# BFS steps:
# 1. Start from the given vertex.
# 2. Mark it as visited.
# 3. Add it to the queue.
# 4. Remove a vertex from the queue.
# 5. Visit its unvisited neighbours and add them
#    to the queue.
# 6. Repeat until the queue is empty.
#
# BFS starting from A:
#
# A -> B -> C -> D -> E -> F -> G -> H
#
# ============================================================
# DFS - DEPTH FIRST SEARCH
# ============================================================
#
# DFS explores as deeply as possible before backtracking.
#
# Uses STACK (LIFO) or recursion.
# LIFO = Last In, First Out.
#
# DFS steps:
# 1. Start from the given vertex.
# 2. Mark it as visited.
# 3. Visit an unvisited neighbour.
# 4. Continue deeper until no unvisited neighbour exists.
# 5. Backtrack and continue.
#
# DFS starting from A:
#
# A -> B -> E -> H -> F -> C -> G -> D
#
# Note: These BFS and DFS outputs assume alphabetical
# neighbour order.
#
# ============================================================
# DIFFERENCE BETWEEN BFS AND DFS
# ============================================================
#
# BFS:
# - Breadth First Search
# - Visits level by level
# - Uses Queue
# - FIFO
#
# DFS:
# - Depth First Search
# - Goes deep before backtracking
# - Uses Stack or Recursion
# - LIFO
#
# ============================================================
# DIFFERENCE BETWEEN ADJACENCY MATRIX AND LIST
# ============================================================
#
# Adjacency Matrix:
# - Uses a 2D matrix.
# - 1 represents an edge.
# - 0 represents no edge.
# - Space complexity: O(V^2)
#
# Adjacency List:
# - Stores neighbours of each vertex.
# - Uses less space for sparse graphs.
# - Space complexity: O(V + E)
#
# ============================================================
# TIME COMPLEXITIES
# ============================================================
#
# LINEAR SEARCH:
# Best Case  : O(1)
# Worst Case : O(n)
#
# BINARY SEARCH:
# Best Case  : O(1)
# Worst Case : O(log n)
#
# BUBBLE SORT (this program):
# Best Case  : O(n^2)
# Average    : O(n^2)
# Worst Case : O(n^2)
#
# MERGE SORT:
# Best Case  : O(n log n)
# Worst Case : O(n log n)
#
# QUICK SORT:
# Best Case  : O(n log n)
# Average    : O(n log n)
# Worst Case : O(n^2)
#
# BFS:
# Time Complexity: O(V + E) using adjacency list
#
# DFS:
# Time Complexity: O(V + E) using adjacency list
#
# ============================================================
#                    END OF REVISION
# ============================================================