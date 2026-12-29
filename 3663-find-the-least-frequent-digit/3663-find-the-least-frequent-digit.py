class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:

        dicty = dict()
        listt = []

        while n != 0:
            digit = n % 10
            listt.append(digit)
            n = n // 10

        for i in listt:
            if i not in dicty:
                dicty[i] = 1
            else:
                dicty[i] += 1

        dicty = sorted(dicty.items(), key=lambda item: (item[1],item[0]))

        return dicty[0][0]