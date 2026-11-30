class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        
        abcdluuu = "abcdefghijklmnopqrstuvwxyz"
        
        if len(sentence) < 26 :
            return False


        for i in abcdluuu :
            if i not in sentence :
                return False

        return True