class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        
        sentence = sentence.split()

        if len(sentence) == 1 :
            if sentence[0][0] == sentence[0][-1] :
                return True
            else :
                return False


        for i,word in enumerate(sentence) :
            
            start = word[0]
            if i != 0 and last != start :
                    return False
            last = word[-1]

        if last != sentence[0][0] :
            return False


        return True
            