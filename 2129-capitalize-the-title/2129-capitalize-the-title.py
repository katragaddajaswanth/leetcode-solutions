class Solution:
    def capitalizeTitle(self, title: str) -> str:
        
        a = title.split(" ")

        for index, i in enumerate(a) :

            if len(i) <= 2 :
                a[index] = i.lower()
            else :
                a[index] = i[0].upper() + i[1:].lower()

        chinthaku = " ".join(a)

        return chinthaku