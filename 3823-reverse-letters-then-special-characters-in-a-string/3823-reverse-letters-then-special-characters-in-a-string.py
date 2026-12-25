class Solution:
    def reverseByType(self, s: str) -> str:
        
        a = []
        c = []
        index = []
        for i in range(len(s)) :
            if s[i].isalpha() :
                a.append(s[i])
            else :
                c.append(s[i])
                index.append(i)


        a = a[::-1]
        c = c[::-1]
        k = 0
        j = 0
        res = ""

        for i in range(len(s)) :
            if i in index :
                res += c[k]
                k+=1
            else :
                res += a[j]
                j+=1

        return res

