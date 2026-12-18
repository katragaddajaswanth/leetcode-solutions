class Solution:
    def answerQueries(self, nums: list[int], queries: list[int]) -> list[int]:
        
        nums = sorted(nums) 

        listt = []
        for i in range(len(queries)) :
            sume = 0
            count = 0

            for j in range(len(nums)) :
                sume += nums[j]

                if sume <= queries[i] :
                    count += 1
                else :
                    break
                
            listt.append(count)

        return listt