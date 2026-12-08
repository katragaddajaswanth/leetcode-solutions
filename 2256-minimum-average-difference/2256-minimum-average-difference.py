class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        
        chinna = float("inf")
        sume = sum(nums)
        left = 0

        for i in range(len(nums)) :

            left +=nums[i]
            if i == len(nums) - 1 :
                right = 0 
                a = abs(left//(i+1) - right)
            else :
                right = sume - left
                a = abs((left//(i+1))-(right//(len(nums)-i-1)))

            print(left,right)
            print(a)
            if a < chinna :
                chinna = a 
                index = i


        return index