class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        
        prev = 0
        num = ""

        for i in s + " " :
            if i.isdigit() :
                num+=i

            elif num :
                if int(num) <= prev :
                    return False
                prev = int(num)
                num = ""

        return True
                 