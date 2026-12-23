class TrieNode:
    def __init__(self):
        self.tail = False
        self.nexts = [None] * 10

    def insert(self, numbers: str):
        if numbers:
            idx = ord(numbers[0]) - 48
            if not self.nexts[idx]:
                self.nexts[idx] = TrieNode()
            self.nexts[idx].insert(numbers[1:])
        else:
            self.tail = True


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, num: int):
        self.root.insert(str(num))

    def query(self, num: int):
        numbers = str(num)
        n = len(numbers)
        cursor = self.root
        pfx = 0
        while pfx < n and cursor:
            idx = ord(numbers[pfx]) - 48
            cursor = cursor.nexts[idx]
            pfx += 1
            if pfx == n and cursor:
                return pfx
        return pfx - 1


class Solution:
    def longestCommonPrefix(self, arr1: List[int], arr2: List[int]) -> int:
        pfx_tree = Trie()
        cpfx_len = 0
        for n1 in arr1:
            pfx_tree.insert(n1)
        for n2 in arr2:
            cpfx_len = max(cpfx_len, pfx_tree.query(n2))
        return cpfx_len


if __name__ == "__main__":
    assert Solution().longestCommonPrefix([1, 10, 100], [1000]) == 3
    assert Solution().longestCommonPrefix([13, 27, 45], [21, 27, 48]) == 2
    assert Solution().longestCommonPrefix([32, 33, 35], [10, 12, 32]) == 2
