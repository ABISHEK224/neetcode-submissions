class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        current = []

        def backtrack(open_count,close_count):
            if n*2 == (open_count+close_count):
                result.append("".join(current))
                return
            
            if open_count<(n*2/2):
                current.append("(")
                backtrack(open_count+1,close_count)
                current.pop()
            
            if close_count<open_count:
                current.append(")")
                backtrack(open_count,close_count+1)
                current.pop()
            
        backtrack(0,0)
        return result