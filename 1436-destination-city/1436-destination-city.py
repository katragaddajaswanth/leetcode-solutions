class Solution:
    def destCity(self, paths: list[list[str]]) -> str:

        listt = []
        for i in paths:
            listt.append(i[0])

        for i in paths:
            if i[1] not in listt:
                return i[1]