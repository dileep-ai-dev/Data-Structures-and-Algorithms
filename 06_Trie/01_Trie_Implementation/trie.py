
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root

        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()

            curr = curr.children[ch]

        curr.is_end = True

    def search(self, word: str) -> bool:
        curr = self.root

        for ch in word:
            if ch not in curr.children:
                return False

            curr = curr.children[ch]

        return curr.is_end

    def starts_with(self, prefix: str) -> bool:
        curr = self.root

        for ch in prefix:
            if ch not in curr.children:
                return False

            curr = curr.children[ch]

        return True


# Testing
if __name__ == "__main__":
    trie = Trie()

    trie.insert("apple")
    trie.insert("banana")
    trie.insert("app")

    print(trie.search("apple"))       # True
    print(trie.search("app"))         # True
    print(trie.search("ap"))          # False
    print(trie.starts_with("ap"))     # True
    print(trie.starts_with("ban"))    # True
    print(trie.starts_with("cat"))    # False
