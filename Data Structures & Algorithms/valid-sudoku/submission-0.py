class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = [set() for _ in range(9)]
        subs = [set() for _ in range(9)]
        
        for row, r_list in enumerate(board):
            row_seen = set()
            for col, num in enumerate(r_list):
                if num == '.':
                    continue

                # handle row
                if num in row_seen:
                    return False
                else:
                    row_seen.add(num)

                # handle column
                if num in cols[col]:
                    return False
                else:
                    cols[col].add(num)
                
                # handle sub-boxes
                idx = 3 * (row//3) + col//3
                if num in subs[idx]:
                    return False
                else:
                    subs[idx].add(num)

        return True
        