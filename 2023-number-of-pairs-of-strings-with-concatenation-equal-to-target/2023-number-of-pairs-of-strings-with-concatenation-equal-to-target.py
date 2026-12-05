class Solution:
    def numOfPairs(self, nums: list[str], target: str) -> int:
        
        count = 0 

        for i in range(len(nums)) :
            for j in range(len(nums)) :

                if i != j :
                    ans = nums[i] + nums[j]

                    if ans == target :
                        count+=1


        return count
