class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
        
        words = text.split(" ")

        
        wrod = []
        for i in range(len(words)) :
            
            for j in brokenLetters :

                if j in words[i] and i not in wrod :
                    wrod.append(i)

        count = len(words) - len(wrod)
        return count