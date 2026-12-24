# Heap Fundamentals

## Topics Covered

1. What is a Heap?
2. Complete Binary Tree
3. Min Heap
4. Max Heap
5. Heap Property
6. Heap vs Binary Search Tree
7. Array Representation of Heap

## Heap

A Heap is a Complete Binary Tree that follows a specific ordering property.

### Complete Binary Tree

- All levels are completely filled except possibly the last level.
- The last level is filled from left to right.

### Min Heap

The parent node is always smaller than or equal to its children.

The smallest element is at the root.

### Max Heap

The parent node is always greater than or equal to its children.

The largest element is at the root.

## Heap vs BST

| Heap | BST |
|---|---|
| Complete Binary Tree | Binary Search Tree |
| Parent-child ordering | Left and right subtree ordering |
| Root gives minimum or maximum | In-order traversal gives sorted values |

## Array Index Formulas

For index `i`:

- Parent: `(i - 1) // 2`
- Left Child: `2 * i + 1`
- Right Child: `2 * i + 2`

## Complexity

| Operation | Complexity |
|---|---|
| Peek Root | O(1) |
| Search | O(n) |
| Insert | O(log n) |
| Delete Root | O(log n) |

## Status

Completed.