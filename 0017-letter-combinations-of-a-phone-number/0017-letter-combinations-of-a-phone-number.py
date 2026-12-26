class Solution:
    def letterCombinations(self, digits: str) -> list[str]:

        if not digits:
            return []

        word = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        final = [""]

        for i in digits:
            temp = []

            for j in final:
                for k in word[i]:
                    temp.append(j + k)

            final = temp

        return final
        