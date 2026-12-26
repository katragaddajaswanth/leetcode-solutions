class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        
        dicty = {}

        for i in bulbs :
            if i in dicty :
                dicty[i] = 1 - dicty[i]
            else :
                dicty[i] = 1

        res = []
        for i,k in dicty.items() :
            if k == 1 :
                res.append(i)
        
        res = sorted(res)
        return res