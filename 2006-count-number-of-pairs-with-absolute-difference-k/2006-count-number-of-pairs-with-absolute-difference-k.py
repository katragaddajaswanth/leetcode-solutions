class Solution:
    def countKDifference(self, nums: list[int], k: int) -> int:
        
        count = 0
        for i in range(len(nums)) :
            for j in range(i+1, len(nums)) :
                a = abs(nums[i] - nums[j])
                if a == k :
                    count +=1

        return count