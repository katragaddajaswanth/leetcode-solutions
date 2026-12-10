class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        
        a = len(word1)
        b = len(word2) 

        c = a if a > b else b
        res = ""

        for i in range(c) :

            if i < a :
                res+=word1[i]
            if i < b :
                res+=word2[i]


        return res 
