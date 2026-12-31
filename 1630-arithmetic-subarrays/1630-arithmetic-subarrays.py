class Solution:
    def checkArithmeticSubarrays(self, nums: list[int], l: list[int], r: list[int]) -> list[bool]:
        
        listt = []

        for i in range(len(l)) :
            a = sorted(nums[l[i]:r[i]+1])
            flag = 0
            for j in range(1,len(a)) :
                if abs(a[0] - a[1]) != abs(a[j-1] - a[j]) :
                    flag = 1
                    break
                
            if flag :
                listt.append(False)
            else :
                listt.append(True)

        return listt