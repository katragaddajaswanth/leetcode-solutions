class Solution:
    def findLucky(self, arr: list[int]) -> int:
        
        arr = sorted(arr)
        arr = arr[::-1]
        for i in arr :
            if arr.count(i) == i :
                return i

        return -1