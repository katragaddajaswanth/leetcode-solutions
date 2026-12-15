class Solution:
    def repeatedCharacter(self, s: str) -> str:
        
        dicty = dict()
        for i in range(len(s)) :
            if s[i] in dicty :
                dicty[s[i]]+=1
            else :
                dicty[s[i]] = 1

            if dicty[s[i]] == 2 :
                return s[i]