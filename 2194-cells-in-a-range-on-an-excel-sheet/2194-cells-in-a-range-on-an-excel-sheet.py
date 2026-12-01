class Solution:
    def cellsInRange(self, s: str) -> list[str]:
        
        start = int(s[1])
        end = int(s[-1])

        modhalu = ord(s[0])
        chivara = ord(s[-2])

        i = 0
        chinthakay = []
        j = modhalu

        while j <= chivara :
        
            k = start
            while k <= end:
                chinthakay.append(chr(j)+str(k))
                k+=1

            j+=1

        return chinthakay
             
