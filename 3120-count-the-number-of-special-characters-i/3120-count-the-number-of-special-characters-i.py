class Solution:
    def numberOfSpecialChars(self, word: str) -> int:

        visited = []
        count = 0

        for i in word:
            a = i.upper()
            b = i.lower()

            if a in word and b in word and a not in visited:
                visited.append(a)
                count += 1

        return count