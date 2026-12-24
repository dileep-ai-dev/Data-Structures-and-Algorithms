
# Heap Fundamentals

heap = [10, 20, 30, 40, 50, 60, 70]

# Root node
print("Root:", heap[0])

# Parent of index 4
index = 4
parent = (index - 1) // 2
print("Parent of 50:", heap[parent])

# Children of index 1
left = 2 * 1 + 1
right = 2 * 1 + 2

print("Left child:", heap[left])
print("Right child:", heap[right])

# Parent-child index formulas
def parent_index(i):
    return (i - 1) // 2

def left_child_index(i):
    return 2 * i + 1

def right_child_index(i):
    return 2 * i + 2
