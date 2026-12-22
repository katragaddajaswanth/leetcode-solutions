class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        
        char = []
        minus = []
        notchar = []
        for i in range(len(s)) :
            if s[i].isalpha() :
                char.append(s[i])
            else :
                minus.append(i)
                notchar.append(s[i])
        char = char[::-1]

        res = ""
        j = 0
        k = 0
        for i in range(len(s)) :
            if i in minus :
                res+=notchar[k]
                k+=1
            else :
                res+=char[j]
                j+=1

        return res