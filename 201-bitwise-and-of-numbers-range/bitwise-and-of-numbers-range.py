class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        if left == 0 or right == 0:
            return 0
        bit = 0
        while left != right:
            left = left >> 1
            right = right >> 1
            bit += 1
        return left << bit