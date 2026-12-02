class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        for i in range(31, -1, -1):
            if n >= 2**i:
                res += 1
                n = ~(1 << i) & n
            if n == 0:
                break
        
        return res
