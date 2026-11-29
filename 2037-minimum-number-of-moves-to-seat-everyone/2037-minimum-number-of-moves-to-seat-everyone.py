class Solution:
    def minMovesToSeat(self, seats: list[int], students: list[int]) -> int:
        
        seats.sort()
        students.sort()
        moves = 0

        for i in range(len(students)) :
                
            temp = abs(students[i] - seats[i])
            moves+=temp

        return moves
                    
