# 07 - Trie

## Overview

A Trie is a tree-based data structure used to store and search strings efficiently.

It is also known as a Prefix Tree.

Tries are useful for autocomplete systems, dictionaries, spell checkers, and prefix-based searching.

## Topics Covered

1. Trie Fundamentals
2. TrieNode Implementation
3. Insert Operation
4. Search Operation
5. Prefix Search
6. Wildcard Search
7. DFS and Backtracking

## Important Concepts

- TrieNode
- Children Dictionary
- End of Word Marker
- Shared Prefixes
- DFS
- Recursion
- Backtracking
- Wildcard Character (.)

## Time Complexity

Let L be the length of the word or prefix.

| Operation | Complexity |
|---|---|
| Insert | O(L) |
| Search | O(L) |
| Prefix Search | O(L) |
| Wildcard Search | Worst case O(K^L) |

K represents the maximum number of possible children per node.

## LeetCode Problems

- [208. Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/)
- [211. Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/)

## Learning Outcome

- Implemented Trie from scratch.
- Understood shared prefixes.
- Implemented insertion, searching, and prefix searching.
- Used DFS and recursion for wildcard searching.
- Practiced backtracking.
- Solved LeetCode #208 and #211.

## Status

Core Trie concepts and practical implementations completed.