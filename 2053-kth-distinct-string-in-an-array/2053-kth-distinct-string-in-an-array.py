class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:

        distict = []
        repeated = []

        for i in arr:
            if i not in distict and i not in repeated:
                distict.append(i)
            elif i in distict:
                distict.remove(i)
                repeated.append(i)

        if len(distict) < k:
            return ""
        else:
            return distict[k-1]