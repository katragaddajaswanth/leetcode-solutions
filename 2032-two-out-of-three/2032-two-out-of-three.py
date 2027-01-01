class Solution:
    def twoOutOfThree(
        self, nums1: List[int], nums2: List[int], nums3: List[int]
    ) -> List[int]:
        n1, n2, n3 = len(nums1), len(nums2), len(nums3)
        x, y, z = {}, {}, {}
        for i in range(n1):
            x[nums1[i]] = 1
        for i in range(n2):
            y[nums2[i]] = 1
        for i in range(n3):
            z[nums3[i]] = 1
        ans = []
        for i in range(1, 101):
            if (i in x and i in y) or (i in x and i in z) or (i in y and i in z):
                ans.append(i)
        return ans