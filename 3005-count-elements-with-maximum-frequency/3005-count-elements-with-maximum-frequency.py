class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        
        a = []
        for i in nums :
            a.append(nums.count(i))

        count = 0
        for i in nums :
            if nums.count(i) == max(a) :
                count +=1

        return count