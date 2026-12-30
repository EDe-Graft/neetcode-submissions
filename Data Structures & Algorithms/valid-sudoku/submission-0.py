class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #3 dictionaries to store values
        rowDict, columnDict, gridDict = {}, {}, {}

        for r in range(len(board)):
            row = board[r]
            for c in range(len(row)):
                #update row
                rowDict[r] = rowDict.get(r, set())
                if board[r][c] != "." and board[r][c] in rowDict[r]:
                    return False
                else:
                    rowDict[r].add(board[r][c])

                #update column
                columnDict[c] = columnDict.get(c, set())
                if board[r][c] != "." and board[r][c] in columnDict[c]:
                    return False
                else:
                    columnDict[c].add(board[r][c])

                #create unique identifier for each grid
                gridId = (r // 3, c // 3)
                #update grid
                gridDict[gridId] = gridDict.get(gridId, set())
                if board[r][c] != "." and board[r][c] in gridDict[gridId]:
                    return False
                else:
                    gridDict[gridId].add(board[r][c])

        return True