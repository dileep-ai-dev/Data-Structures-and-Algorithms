
# Advanced Binary Tree Problems

## Topics Covered

1. Maximum Path Sum
2. Maximum Width of Binary Tree

## 1. LeetCode 124 - Binary Tree Maximum Path Sum

- Technique: Postorder DFS
- Approach:
  - Calculate left and right subtree gains.
  - Ignore negative contributions.
  - Update the global maximum using both branches.
  - Return only the maximum single branch to the parent.
- Time Complexity: O(N)
- Auxiliary Space: O(H)
- Status: Accepted

## 2. LeetCode 662 - Maximum Width of Binary Tree

- Technique: Level Order Traversal (BFS)
- Approach:
  - Assign positional indices to nodes.
  - Left child: 2 * index
  - Right child: 2 * index + 1
  - Calculate width using right_index - left_index + 1.
- Time Complexity: O(N)
- Auxiliary Space: O(N)
- Status: Accepted

## Learning Outcome

Practiced advanced recursive tree problems and BFS with positional indexing.
