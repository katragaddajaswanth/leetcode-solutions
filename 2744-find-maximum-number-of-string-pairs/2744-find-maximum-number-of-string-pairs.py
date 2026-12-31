class Solution:
    def maximumNumberOfStringPairs(self, words: List[str]) -> int:
        
        dicty = {}

        for i in words :
            i = "".join(sorted(i))
            if i in dicty :
                dicty[i] += 1
            else :
                dicty[i] = 1

        count = 0
        for i,k in dicty.items() :
            if dicty[i] == 2 :
                count +=1 

        return count