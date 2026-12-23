class Solution:
    def reverseBits(self, n: int) -> int:
        shift = ""
        while n > 0:
            shift = shift + f"{n&1}"
            n = n >> 1
        print(shift)
        if len(shift) != 32:
            shift = shift + "0"*(32-len(shift))
        print(shift)
        return int(shift,2)