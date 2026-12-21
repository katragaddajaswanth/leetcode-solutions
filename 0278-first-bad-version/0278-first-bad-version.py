class Solution:
    def firstBadVersion(self, n: int) -> int:

        left = 1
        right = n
        middle = (left + right) // 2

        flag = isBadVersion(middle) and (
            middle == 1 or not isBadVersion(middle-1)
        )

        while not flag:

            if isBadVersion(middle):
                right = middle - 1

            else:
                left = middle + 1

            middle = (left + right) // 2

            flag = isBadVersion(middle) and (
                middle == 1 or not isBadVersion(middle-1)
            )

        return middle