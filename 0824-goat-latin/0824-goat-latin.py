class Solution:
    def toGoatLatin(self, sentence: str) -> str:
        
        words = sentence.split(" ")

        vowels = "aeiouAEIOU"

        res = ""
        for i,word in enumerate(words) :
            
            if word[0] not in vowels :
                res+= word[1:] + word[:1] + "ma"
                for i in range(i+1) :
                    res+="a"
            else :
                res+=word + "ma"
                for i in range(i+1) :
                    res+="a"
            res += " "
       
        s = len(res)
        return res[:s-1]
        