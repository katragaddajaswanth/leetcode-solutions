class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        
        for i in range(len(s)) :
            rot = goal[i:] + goal[:i]
            if rot == s :
                return True

        return False 