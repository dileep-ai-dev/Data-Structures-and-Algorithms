# LeetCode 208 - Implement Trie (Prefix Tree)

## Problem

Implement a Trie data structure with the following operations:

1. insert(word)
2. search(word)
3. startsWith(prefix)

## Approach

Used a TrieNode class with:

- children dictionary
- is_end boolean marker

### Insert

Traverse the word character by character and create missing nodes.

Mark the final node as the end of a word.

### Search

Traverse the Trie and check whether the final node marks the end of a complete word.

### startsWith

Traverse the Trie and check whether the entire prefix path exists.

Unlike search(), startsWith() does not need to check the end-of-word marker.

## Complexity

Let L be the length of the input string.

| Operation | Time Complexity |
|---|---|
| Insert | O(L) |
| Search | O(L) |
| startsWith | O(L) |

## Status

Accepted on LeetCode.