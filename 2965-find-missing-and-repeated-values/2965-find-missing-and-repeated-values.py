class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        
        listt = []

        for i in grid :
            for j in i :
                listt.append(j)

        n = len(listt)

        for i in range(1,n+1) :
            if i in listt :
                listt.remove(i)
            else :
                missed = i

        return [listt[0],missed
        ]