class Solution:

    def generateParenthesis(self, n: int) -> List[str]:
        # 在目前狀態下做判斷（能不能選這個選項）
        # 如果可以，就把新的狀態傳進遞迴繼續往下鑽
        # 遞迴回來後，原本的狀態還在，所以可以嘗試下一個選項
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

        