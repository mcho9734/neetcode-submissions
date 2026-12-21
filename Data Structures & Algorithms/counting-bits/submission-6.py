class Solution:
    def countBits(self, n: int) -> List[int]:
        output = []
        for i in range(n+1):
            count = 0
            for x in range(12):
                if 1 << x & i:
                    count += 1
            output.append(count)
        return output