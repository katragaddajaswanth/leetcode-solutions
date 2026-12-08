class Solution:
    def divideString(self, s: str, k: int, fill: str) -> list[str]:
        

        listt = []
        count = 0 
        string = ""
        for i in s :
            if count <= k :
                count+=1
                string+=i

            if count == k :
                listt.append(string)
                count = 0
                string = ""

        if string :
            while len(string) < k :
                string+=fill
            listt.append(string)
            
        return listt
                
            