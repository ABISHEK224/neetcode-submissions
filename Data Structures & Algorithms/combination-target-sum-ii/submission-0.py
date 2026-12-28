class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        current = []
        total=0
        candidates.sort()
        def backtrack(i,total):
            if total==target:
                result.append(current.copy())
                return
            if total > target or i >= len(candidates):
                return
            current.append(candidates[i])
            backtrack(i+1,candidates[i]+total)
            poppedElement = current.pop()
            while i+1 <len(candidates) and candidates[i+1]==poppedElement :
                i+=1
            backtrack(i+1,total)
        backtrack(0,total)
        return result
        