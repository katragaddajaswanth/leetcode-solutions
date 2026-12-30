class Solution:
    def beautySum(self, s: str) -> int:
        
        count = 0

        for i in range(len(s)):
            for j in range(i + 1, len(s) + 1) :

                sub = s[i:j]
                a = []

                for k in set(sub) :
                    a.append(sub.count(k))
                
                count += max(a) - min(a)

        return count
