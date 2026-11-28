class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:

        dicty = []

        for i in range(len(names)):
            dicty.append((names[i], heights[i]))

        sorted_dicty = sorted(dicty, key=lambda item: item[1], reverse=True)

        res = []

        for i in sorted_dicty:
            res.append(i[0])

        return res