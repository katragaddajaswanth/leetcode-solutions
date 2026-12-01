class Solution:
    def sortVowels(self, s: str) -> str:
        
        vowels = "AEIOUaeiou"
        order = []
        for i in range(len(s)) :
            if s[i] in vowels :
                order.append(s[i])

        order.sort()
        j = 0
        Birla_opus = []
        for i in range(len(s)) :
            if s[i] not in vowels :
                Birla_opus +=s[i]
            else :
                Birla_opus +=order[j]
                j+=1

        return "".join(Birla_opus)




        
