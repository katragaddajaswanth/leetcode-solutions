class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        
        listt = list()
        for i in grid :
            for j in i :
                listt.append(j)

        count = 0
        for i in listt :
            if i < 0 :
                count+=1

        return count
