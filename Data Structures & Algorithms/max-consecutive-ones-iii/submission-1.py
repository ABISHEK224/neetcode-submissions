class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        left,right = 0,0
        numZeros = 0
        maxW=0

        while left<=right and right<len(nums):
            if nums[right]==1:
                right+=1
            else:
                numZeros+=1
                right+=1
            
            if numZeros > k:
                if nums[left] == 0:
                    numZeros-=1
                    left+=1
                else:
                    left+=1
            maxW = max(maxW, right-left)
        return maxW
                    


        