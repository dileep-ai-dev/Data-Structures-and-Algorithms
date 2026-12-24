# Priority Queue

## Topics Covered

1. Normal Queue vs Priority Queue
2. Priority-Based Processing
3. Min Heap as Priority Queue
4. Insertion and Removal
5. Tuple-Based Priority Queue

## Normal Queue

A normal Queue follows FIFO (First In, First Out).

## Priority Queue

A Priority Queue processes elements based on their priority instead of insertion order.

A Min Heap can implement a Priority Queue efficiently when a smaller number represents a higher priority.

## Complexity

| Operation | Complexity |
|---|---|
| Access Highest Priority | O(1) |
| Insert | O(log n) |
| Remove Highest Priority | O(log n) |

## Status

Priority Queue implemented using Python heapq.