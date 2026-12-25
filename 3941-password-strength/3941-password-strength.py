class Solution:
    def passwordStrength(self, password: str) -> int:
        
        pas = list(set(password))
        balam = 0

        for i in pas :
            if i >= 'a' and i <= 'z' :
                balam+=1
            if i >= 'A' and i <= 'Z' :
                balam+=2
            if i >= '0' and i <= '9' :
                balam+=3
            if i in  "!@#$":
                balam+=5

        return balam