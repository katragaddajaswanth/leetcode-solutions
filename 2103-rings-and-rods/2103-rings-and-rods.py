class Solution:
    def countPoints(self, rings: str) -> int:
        
        dicty = {}

        for i in range(1,len(rings),2) :
            if int(rings[i]) not in dicty :
                dicty[int(rings[i])] = rings[i-1]
            else :
                dicty[int(rings[i])] += rings[i-1]

        count = 0
        for i,k in dicty.items() :
            if "B" in k and "G" in k and "R" in k :
                count +=1

        return count