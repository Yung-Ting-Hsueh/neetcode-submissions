class Solution:

    def generateParenthesis(self, n: int) -> List[str]:
        def backtrack(s: str, open_count:int, close_count:int, result:List[str]):
            if len(s) == 2*n:
                result.append(s)
                return
            # 走 open
            if open_count < n:
                backtrack(s + '(', open_count + 1, close_count, result)
            # 走 close
            if open_count > close_count:
                backtrack(s + ')', open_count, close_count + 1, result)
        res = [] 
        backtrack('', 0, 0, res)
        return res

        