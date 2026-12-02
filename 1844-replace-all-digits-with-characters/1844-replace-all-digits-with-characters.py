class Solution:
    def replaceDigits(self, s: str) -> str:
        
        blehhh = ""
        for i in range(len(s)) :
            if s[i].isdigit() : 
                blehhh+=chr(ord(s[i-1])+int(s[i]))
            else :
                blehhh+=s[i]

        return blehhh
                