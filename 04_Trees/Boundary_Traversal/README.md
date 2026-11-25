
# Boundary Traversal of Binary Tree

## Concept
Boundary Traversal visits the outer boundary of a binary tree in anti-clockwise order.

## Three Main Components

1. Left Boundary: Collects left boundary nodes, excluding leaves.
2. Leaf Nodes: Collects all leaf nodes from left to right.
3. Right Boundary: Collects right boundary nodes, excluding leaves, in bottom-to-top order.

## Approach
- Traverse the left boundary.
- Collect all leaf nodes using recursion.
- Traverse the right boundary.
- Reverse the right boundary.
- Combine all three parts.

## Complexity
- Time Complexity: O(N)
- Auxiliary Space: O(N), including traversal storage and recursion stack.

## Implementation
See `boundary_traversal.py`.

## Status
- [x] Boundary traversal implementation
- [x] Single-node edge case handled
