class Solution:
    def sortSentence(self, s: str) -> str:
        
        array = s.split(" ")
        puski = [""]*len(array)
        for i in array :
            digit = int(i[-1])
            puski[digit-1] = i[:-1]


        return " ".join(puski)