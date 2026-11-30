class Solution:
    def decodeMessage(self, key: str, message: str) -> str:

        tic_tac = ""
        key = key.replace(" ","")
        key = "".join(dict.fromkeys(key))

        for i in message:

            if i == " ":
                tic_tac += " "
                continue

            lappam = key.find(i)
            tic_tac += chr(97 + lappam)

        return tic_tac