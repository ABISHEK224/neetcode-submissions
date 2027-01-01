class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        left,right=0,0
        maxC = float("-inf")
        current = 0

        while left<=right and right<len(nums):
            if nums[right]==1:
                current+=1
            else:
                current = 0
                left=right
            maxC = max(maxC, current)
            right+=1
        return maxC

            
        