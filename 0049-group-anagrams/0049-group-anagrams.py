class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        pedha_yawk = {}

        for i in strs:
            yawk = "".join(sorted(i))

            if yawk not in pedha_yawk:
                pedha_yawk[yawk] = []

            pedha_yawk[yawk].append(i)

        return list(pedha_yawk.values())