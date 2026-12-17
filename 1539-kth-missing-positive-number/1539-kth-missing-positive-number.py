class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        
        a = list(range(1,1001))
        count = 0 
        res = 0
        i = 1
        while True :
            
            if not i in arr :
                count +=1

            if count == k :
                res = i
                break
            i+=1
            
        return i