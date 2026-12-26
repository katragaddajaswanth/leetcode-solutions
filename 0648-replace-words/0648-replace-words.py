class Solution:
    def replaceWords(self, dicty: list[str], sentence: str) -> str:
        
        dicty.sort()
        res = []
        j = 0
        for i in sentence.split():

            for j in dicty :
                if i.startswith(j) :
                    res.append(j)
                    break
            else :
                res.append(i)

        return (" ").join(res)