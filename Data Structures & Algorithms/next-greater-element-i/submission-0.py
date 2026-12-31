class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        stack = []
        result = [-1]*len(nums1)

        for i,n in enumerate(nums1):
            stack.append(n)
            j=nums2.index(n)
            while stack and j<len(nums2):
                if nums2[j]> stack[-1]:
                    stack.pop()
                    result[i] = nums2[j]
                j+=1
        return result

        