class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        current = []
        def backtrack(i):
            print("current",current)
            if i ==len(nums):
                result.append(current.copy())
                return

            current.append(nums[i])
            backtrack(i+1)
            print("next backtrack",nums[i])
            current.pop()
            backtrack(i+1)


        backtrack(0)
        return result

        