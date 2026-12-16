class Solution:
    def arrangeWords(self, text: str) -> str:
        
        array = text.split()
        dicty = dict()
        
        for i in range(len(array)) :
            dicty[i] = len(array[i])

        dicty = dict(sorted(dicty.items(), key=lambda item: item[1]))

        result = ""
        for i,k in dicty.items() :
            
            result+=array[i].lower()
            result+=" "
        
        result = result[:len(result)-1]
        result = result[0].upper() + result[1:]

        return result
            
            