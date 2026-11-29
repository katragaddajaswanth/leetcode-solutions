class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        
        vankay = []

        for i in candies :
            if i + extraCandies >= max(candies) :
                vankay.append(True)
            else :
                vankay.append(False)

        return vankay        