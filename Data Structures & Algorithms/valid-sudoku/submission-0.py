class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        boxes = {}
        rows = {}
        cols = {}
                

                
        for r, row in enumerate(board):
            for c, val in enumerate(row):
                
                if val == ".":
                    continue

                box = (r // 3, c // 3)
                
                if r not in rows:
                    rows[r] = set()

                if c not in cols:
                    cols[c] = set()

                if box not in boxes:
                    boxes[box] = set()

                if (val in rows[r]) or (val in cols[c]) or (val in boxes[box]):
                    return False

                rows[r].add(val)
                cols[c].add(val)
                boxes[box].add(val)
        
        return True