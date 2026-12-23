class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        word = ""

        for ch in path + "/":
            if ch == "/":
                if word == "..":
                    if stack:
                        stack.pop()
                elif word != "" and word != ".":
                    stack.append(word)

                word = ""
            else:
                word += ch

        if len(stack) == 0:
            return "/"

        return "/" + "/".join(stack)