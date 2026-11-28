class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        
        manchivi = []
        pichivi = []

        ans = []
        for i in nums :
            if i >= 0 :
                manchivi.append(i)
            else :
                pichivi.append(i)

        i = 0
        while  len(ans) < len(nums) :

            if len(manchivi) > i :
                ans.append(manchivi[i])
            if len(pichivi) > i :
                ans.append(pichivi[i])           
            i+=1

        return ans
