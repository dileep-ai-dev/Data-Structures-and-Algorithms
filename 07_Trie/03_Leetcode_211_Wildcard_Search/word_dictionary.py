
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root

        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()

            curr = curr.children[ch]

        curr.is_end = True

    def search(self, word: str) -> bool:

        def dfs(index, curr):

            if index == len(word):
                return curr.is_end

            if word[index] == ".":
                for child in curr.children.values():
                    if dfs(index + 1, child):
                        return True

                return False

            else:
                if word[index] in curr.children:
                    curr = curr.children[word[index]]
                    return dfs(index + 1, curr)

                return False

        return dfs(0, self.root)


# Local testing
if __name__ == "__main__":
    dictionary = WordDictionary()

    dictionary.addWord("bad")
    dictionary.addWord("dad")
    dictionary.addWord("mad")
    dictionary.addWord("map")

    print(dictionary.search("pad"))   # False
    print(dictionary.search("bad"))   # True
    print(dictionary.search(".ad"))   # True
    print(dictionary.search("b.."))   # True
    print(dictionary.search("..p"))   # True
    print(dictionary.search("...."))  # False
