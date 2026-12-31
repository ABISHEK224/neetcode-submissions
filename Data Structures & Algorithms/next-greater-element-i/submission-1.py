class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        stack = []
        result = [-1]*len(nums1)
        hashMap = {}
        for i,n in enumerate(nums1):
            hashMap[n] = i

        for n in nums2:
            curr = n
            while stack and curr > stack[-1]:
                val = stack.pop()
                result[hashMap[val]] = curr
                
            if curr in hashMap:
                stack.append(curr) 
        return result


        