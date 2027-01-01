class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left ,right = 0,1
        minWindow = float("inf")
        total = 0
        for right in range(len(nums)):
            total+= nums[right]
            while total>=target:
                minWindow = min(minWindow,right-left+1)
                total-=nums[left]
                left+=1

        return 0 if minWindow == float("inf") else minWindow
            
            
                




        