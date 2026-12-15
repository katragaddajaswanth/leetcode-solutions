class Solution:
    def greatestLetter(self, s: str) -> str:
        
        chinthakayy = []
        bucket = []
        for i in s :
            if i.islower() :
                bucket.append(i)

        for i in s :
            if i.isupper() and i.lower() in bucket :
                chinthakayy.append(i)

        chinthakayy = sorted(chinthakayy)
        if not chinthakayy :
            return ""
        return chinthakayy[-1]
