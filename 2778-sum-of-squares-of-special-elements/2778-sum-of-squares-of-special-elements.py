class Solution:
    def sumOfSquares(self, nums: List[int]) -> int:
        
        batani = 0
        n = len(nums)

        for i in range(len(nums)) :

            if n % (i+1) == 0 :

                batani += nums[i]*nums[i]


        return batani