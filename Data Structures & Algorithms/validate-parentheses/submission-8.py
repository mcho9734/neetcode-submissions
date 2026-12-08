class Solution:
    def isValid(self, s: str) -> bool:
        brackets: dict[str, str] = {")": "(", "]": "[", "}": "{"}
        stack: list[str] = []
        for char in s:
            if char in "({[":
                stack.append(char)
            elif len(stack) and brackets[char] == stack[len(stack) - 1]:
                stack.pop(len(stack)-1)
            else:
                return False
        return len(stack) == 0