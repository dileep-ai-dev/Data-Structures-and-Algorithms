# 06 - Heap

## Overview

A Heap is a tree-based data structure that follows two important properties:

1. Complete Binary Tree property.
2. Heap property.

Heaps are mainly used for priority-based processing, priority queues, scheduling, and finding the smallest or largest elements efficiently.

## Topics Covered

1. Heap Fundamentals
2. Min Heap Implementation
3. Max Heap Implementation
4. Build Heap
5. Heap Sort
6. Priority Queue
7. Python heapq Module
8. LeetCode 215 - Kth Largest Element in an Array

## Important Concepts

- Complete Binary Tree
- Min Heap and Max Heap
- Heapify Up and Heapify Down
- Insertion and Deletion
- Bottom-Up Heap Construction
- Heap Sort
- Priority Queue
- Python heapq

## Array Representation

For a zero-based array:

- Parent: `(i - 1) // 2`
- Left Child: `2 * i + 1`
- Right Child: `2 * i + 2`

## Time Complexity

| Operation | Complexity |
|---|---|
| Get Root | O(1) |
| Search | O(n) |
| Insert | O(log n) |
| Delete Root | O(log n) |
| Build Heap | O(n) |
| Heap Sort | O(n log n) |

## LeetCode Problems

- [215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/)

## Learning Outcome

- Implemented Min Heap and Max Heap from scratch.
- Understood Heapify Up and Heapify Down.
- Implemented Build Heap and Heap Sort.
- Practiced Priority Queue operations.
- Used Python heapq.
- Solved the Kth Largest Element problem.

## Status

Core Heap concepts and practical implementations completed.