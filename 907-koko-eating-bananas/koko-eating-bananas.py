class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left = 1
        right = max(piles)

        k = 0
        while left<right:
            
            mid = (left+right)//2
            for i in piles:
                hours = (i + mid - 1)//mid
                k += hours

            if k <= h:
                right = mid
            elif k > h:
                left = mid + 1
            
            k = 0
        return left