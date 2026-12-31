class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        
        a = []
        count = 0

        for i in edges :
            for j in i :
                a.append(j)
            count+=1

        for i in a :
            if a.count(i) == count :
                return i
                    
        