class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        
        sume = 0

        for i in nums :
            if nums.count(i) == 1 :
                sume += i

        return sume