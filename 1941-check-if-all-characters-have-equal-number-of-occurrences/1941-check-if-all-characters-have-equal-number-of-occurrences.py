class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        
        dicty = {}

        for i in s :
            
            if i not in dicty :
                dicty[i] = 1
            else :
                dicty[i]+=1

        prev = dicty[s[0]]
        for i,k in dicty.items() :
        
            if k != prev :
                return False 

            prev = k

        return True 