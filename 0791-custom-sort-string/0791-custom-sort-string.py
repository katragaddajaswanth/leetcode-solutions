class Solution:
    def customSortString(self, order: str, s: str) -> str:
        
        pail_nd_lobely = ""
        for i in order :
            if i in s :
                pail_nd_lobely += i * s.count(i)

        for j in s :
            if j not in order :
                pail_nd_lobely += j

        return pail_nd_lobely


        
            
        