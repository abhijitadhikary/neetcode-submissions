class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n_rows = len(matrix)
        n_cols = len(matrix[0])
        nelem = n_rows*n_cols

        idx_l = 0
        idx_r = nelem-1

        while idx_l <= idx_r:
            idx_m = (idx_l+idx_r) //  2
            r = idx_m // n_cols
            c = (idx_m % n_cols)
            val_c = matrix[r][c]
            
            if val_c == target:
                return True
            elif val_c > target:
                idx_r = idx_m - 1
            else:
                idx_l = idx_m + 1
        return False