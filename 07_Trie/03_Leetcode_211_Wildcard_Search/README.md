# LeetCode 211 - Design Add and Search Words Data Structure

## Problem

Design a data structure that supports:

1. addWord(word)
2. search(word)

The search operation supports the wildcard character '.'.

The wildcard '.' can represent any single character.

## Approach

Used a Trie with recursive Depth-First Search (DFS).

### addWord()

Uses the normal Trie insertion process.

### search()

Uses recursive DFS to explore possible paths.

#### Normal Character

If the current character is a normal letter, follow only the matching child.

#### Wildcard Character (.)

If the current character is '.', explore all available child nodes.

If any branch successfully matches the remaining word and reaches the end of a complete word, return True.

If every branch fails, return False.

## Concepts Used

- Trie
- Recursion
- DFS
- Backtracking
- Wildcard Search

## Complexity

Let L be the search word length and K the maximum number of children per node.

| Operation | Complexity |
|---|---|
| addWord | O(L) |
| search without wildcard | O(L) |
| search with wildcard | Worst case O(K^L) |

## Status

Accepted on LeetCode.