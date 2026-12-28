class Solution:
    def rotate(self, mat: List[List[int]]) -> None:
        m = len(mat)
        n = len(mat[0])

        for i in range(m):
            for j in range(i, n):
                if i != j:
                    mat[i][j], mat[j][i] = mat[j][i], mat[i][j]
        
        # reverse each row
        for val in mat:
            val.reverse()

        