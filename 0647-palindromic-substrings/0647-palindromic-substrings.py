class Solution:
    def countSubstrings(self, s: str) -> int:
        
        huhhh = []
        for i in range(len(s)) :
            chinna_huhh = []
            for j in range(i+1,len(s)+1) :
                chinna_huhh.append(s[i:j])
            huhhh.append(chinna_huhh)

        count = 0
        for i in huhhh :
            for j in i :
                if j == j[::-1] :
                    count+=1

        return count