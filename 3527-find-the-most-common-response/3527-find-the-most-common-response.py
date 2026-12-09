class Solution:
    def findCommonResponse(self, responses: List[List[str]]) -> str:
        
        res = []
        c = {}
        for response in responses :
            listt = set()
            for i in response :
                if i not in listt :
                    if i not in c :
                        c[i] = 1
                    else :
                        c[i]+=1
                    listt.add(i)
        a = max(c.values())
        bonda = []
        for h,i in c.items() :
            
            if i == a :
                bonda.append(h)

        print(bonda)
        return min(bonda)
        