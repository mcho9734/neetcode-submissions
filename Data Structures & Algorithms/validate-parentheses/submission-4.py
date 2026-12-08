class Solution:
    def isValid(self, s: str) -> bool:
        d: dict[str, str] = {")": "(", "]": "[", "}": "{"}
        stack: list[str] = []
        for letter in s:
            if letter in "({[":
                stack.append(letter)
            elif len(stack) > 0 and d[letter] == stack[len(stack) - 1]:
                stack.pop(len(stack)-1)
            else:
                return False
        return len(stack) == 0