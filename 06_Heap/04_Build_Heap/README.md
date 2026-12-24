# Build Heap

## Topics Covered

1. Build Min Heap
2. Build Max Heap
3. Heapify Down
4. Bottom-Up Heap Construction

## What is Build Heap?

Build Heap converts an unordered array into a valid Heap.

Instead of inserting elements one by one, we start from the last non-leaf node and apply Heapify Down towards the root.

## Important Formula

Last non-leaf node:

`(n // 2) - 1`

## Approach

1. Find the last non-leaf node.
2. Start from that index.
3. Apply Heapify Down.
4. Move backwards towards index zero.

## Complexity

- Time: O(n)
- Auxiliary Space: O(1) for the iterative in-place implementation.

## Status

Build Min Heap and Build Max Heap completed.