class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        res=[]
        for c in range(len(matrix[0])):
            temp=[]
            for r in range(len(matrix)):
                temp.append(matrix[r][c])
            res.append(temp)
        return res