class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        
        nums = sorted(nums) 
        listt = []

        for i in range(len(nums)) :
            if nums[i] == target :
                listt.append(i)

        return listt