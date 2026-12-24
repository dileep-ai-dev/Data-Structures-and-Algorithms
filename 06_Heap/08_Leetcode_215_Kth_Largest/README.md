# LeetCode 215 - Kth Largest Element in an Array

## Problem

Given an integer array nums and an integer k, return the kth largest element in the array.

The kth largest element is based on sorted order, not the kth distinct element.

## Approach Used

Max Heap Simulation using Python heapq.

Python heapq implements a Min Heap by default. Negating every number allows us to simulate a Max Heap.

### Steps

1. Negate all array elements.
2. Convert the list into a Heap using heapify().
3. Remove the maximum element k times.
4. Return the negative of the last removed value.

## Complexity

- Time: O(n + k log n)
- Space: O(n)

## Alternative Approach Studied

Maintain a Min Heap of size k.

- Time: O(n log k)
- Space: O(k)

## Status

LeetCode Accepted.