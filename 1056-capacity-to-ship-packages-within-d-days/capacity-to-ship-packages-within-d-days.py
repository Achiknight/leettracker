class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        left = max(weights)
        right = sum(weights)

        while left < right:
            mid = (left + right)//2
            cur_d = 1
            weight = 0
            for i in range(len(weights)):
                
                if weight + weights[i] > mid:
                    weight = 0
                    cur_d += 1
                weight += weights[i]
            if cur_d > days:
                left = mid + 1
            elif cur_d <= days:
                right = mid
        return left