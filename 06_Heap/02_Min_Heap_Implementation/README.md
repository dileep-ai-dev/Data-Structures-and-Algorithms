# Min Heap Implementation

## Topics Covered

1. Min Heap Class
2. Insertion
3. Heapify Up
4. Get Minimum
5. Delete Minimum
6. Heapify Down
7. Is Empty
8. Size

## Min Heap Property

Every parent node must be smaller than or equal to its children.

The minimum element is always available at the root.

## Operations

- insert(value): Adds an element.
- heapify_up(index): Restores the Min Heap property after insertion.
- get_min(): Returns the smallest element.
- delete_min(): Removes the smallest element.
- heapify_down(index): Restores the Min Heap property after deletion.
- is_empty(): Checks whether the Heap is empty.
- size(): Returns the number of elements.

## Complexity

| Operation | Complexity |
|---|---|
| Get Minimum | O(1) |
| Insert | O(log n) |
| Delete Minimum | O(log n) |
| Search | O(n) |

## Status

Completed and tested from scratch.