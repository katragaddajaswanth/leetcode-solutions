class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        
        dicty = {}
        for i in range(len(s)) :
            
            if s[i] not in dicty :
                dicty[s[i]] = s.count(s[i])

        listt = []
        for i,j in dicty.items() :

            listt.append(j)

        listt = sorted(listt)

        a = len(listt) - k 
        ans = 0

        for i in range(a) :
            ans +=listt[i]

        return ans        