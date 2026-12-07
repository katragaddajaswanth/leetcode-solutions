class Solution:
    def splitWordsBySeparator(self, words: List[str], separator: str) -> List[str]:
        
        ans = []
        for i in range(len(words)) :
            string = ""
            for j in range(len(words[i])) :
                
                if words[i][j] == separator :
                    if len(string) > 0 :
                        ans.append(string)
                    string = ""
                else :
                    string+=words[i][j]

            if len(string) > 0 :
                ans.append(string)


        return ans

        return ans

