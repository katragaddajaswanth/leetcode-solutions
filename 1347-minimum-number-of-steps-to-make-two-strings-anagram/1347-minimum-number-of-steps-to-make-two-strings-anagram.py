class Solution:
    def minSteps(self, s: str, t: str) -> int:

        dicty = dict()
        count = 0

        for i in t:
            if i not in dicty:
                dicty[i] = 1
            else:
                dicty[i] += 1

        for i in s:
            if i in dicty and dicty[i] > 0:
                dicty[i] -= 1
            else:
                count += 1

        return count