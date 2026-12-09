class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        

        a = s[:len(s)//2]
        b = s[len(s)//2:]

        vowels = "aeiouAEIOU"
        
        a_count = 0
        b_count = 0
        for i in a :
            if i in vowels :
                a_count+=1
            
        for i in b :
            if i in vowels :
                b_count+=1

        if a_count == b_count :
            return True
        else :
            return False
