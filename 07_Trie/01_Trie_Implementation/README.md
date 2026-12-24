# Trie Implementation

## Topics Covered

1. Trie Fundamentals
2. TrieNode Structure
3. Children Dictionary
4. End of Word Marker
5. Insert Operation
6. Search Operation
7. startsWith Operation

## TrieNode

Each TrieNode contains:

- children: Stores connections to child character nodes.
- is_end: Indicates whether a complete word ends at the current node.

## Operations

### Insert

Creates nodes for characters that do not exist and marks the final node as the end of a word.

### Search

Checks whether a complete word exists in the Trie.

### startsWith

Checks whether a given prefix exists in the Trie.

## Complexity

For a word of length L:

- Insert: O(L)
- Search: O(L)
- startsWith: O(L)

## Status

Implemented and tested from scratch.