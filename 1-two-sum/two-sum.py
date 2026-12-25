class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
             
        for i in range(len(nums)):
            value = nums[i]
            temp = target - value
            if temp in seen:
                return(i,seen[temp])
            else:
                seen[value] = i 
