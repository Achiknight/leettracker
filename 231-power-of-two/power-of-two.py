class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n == 0:
            return False
        if ((n^n-1)+1) == n << 1:
            return True
        return False