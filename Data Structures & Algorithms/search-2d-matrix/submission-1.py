class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows=len(matrix)
        cols=len(matrix[0])
        s=set()
        for i in range(rows):
            for j in range(cols):
                s.add(matrix[i][j])
        if target in s:
            return True
        else:
            return False






        