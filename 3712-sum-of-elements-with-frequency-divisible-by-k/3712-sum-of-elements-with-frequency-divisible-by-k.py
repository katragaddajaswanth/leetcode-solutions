class Solution:
    def sumDivisibleByK(self, nums: List[int], k: int) -> int:

        sume = 0

        for i in range(len(nums)) :
            
            if nums.count(nums[i]) % k == 0 :
        
                sume += nums[i]

        return sume