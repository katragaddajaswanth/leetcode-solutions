class Solution:
    def checkIfExist(self, arr: list[int]) -> bool:
        
        arr.sort()
        for i in range(len(arr)) :
            product = arr[i] * 2 
            lo = 0
            hi = len(arr) - 1
            while lo <= hi :
                mid = ( lo + hi )//2 
                if arr[mid] == product and mid != i :
                    return True 
                elif arr[mid] < product :
                    lo = mid + 1
                else :
                    hi = mid - 1 

        return False