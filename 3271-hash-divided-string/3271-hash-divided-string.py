class Solution:
    def stringHash(self, s: str, k: int) -> str:
        

        res = ""
        a = 0
        sume = 0
        for i in s :

            if a == k :
                a = 0
                sume = sume % 26
                res += chr(97+sume)
                sume = 0
            
            sume += ord(i) - 97
            print(sume,i)
            a+=1

        if a == k :
            sume = sume % 26
            res+=chr(97+sume)

            
        return res
