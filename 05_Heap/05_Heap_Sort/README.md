# Heap Sort

## Topics Covered

1. Heap Sort
2. Max Heap
3. Heapify Down
4. Repeated Root Extraction

## What is Heap Sort?

Heap Sort is a comparison-based sorting algorithm that uses a Heap.

To sort in ascending order:

1. Build a Max Heap.
2. Swap the root (maximum element) with the last element.
3. Reduce the active Heap size.
4. Apply Heapify Down.
5. Repeat until the array is sorted.

## Complexity

| Case | Complexity |
|---|---|
| Best | O(n log n) |
| Average | O(n log n) |
| Worst | O(n log n) |
| Auxiliary Space | O(1) |

Heap Sort is an in-place sorting algorithm and is not stable.

## Status

Implemented and tested.