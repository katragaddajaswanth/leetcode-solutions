class Solution:
    def countSeniors(self, details: List[str]) -> int:
        
        count = 0
        for det in details :
            age = det[11:13]
            age = int(age)
            if age > 60 :
                print(age) 
                count +=1


    
        return count