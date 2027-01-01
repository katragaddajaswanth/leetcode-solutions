class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
         
        listt = [".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]
        dicty = {}
        listy = []

        for i in words : 
        
            string = ""
        
            for j in i :

                string += listt[ord(j) - 97]

            listy.append(string)

        for i in listy :

            if i in dicty :
                dicty[i] += 1
            else :
                dicty[i] = 1


        return len(dicty)
        