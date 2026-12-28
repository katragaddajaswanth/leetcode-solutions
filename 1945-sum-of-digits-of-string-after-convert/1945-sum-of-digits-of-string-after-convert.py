class Solution:
    def getLucky(self, s: str, k: int) -> int:

        sume = 0
        for i in s:
            pos = ord(i) - 96
            sume += pos // 10 + pos % 10    

        k -= 1   

        while k > 0:
            sume2 = 0

            while sume > 0:
                digit = sume % 10
                sume2 += digit
                sume = sume // 10

            sume = sume2
            k -= 1

        return sume