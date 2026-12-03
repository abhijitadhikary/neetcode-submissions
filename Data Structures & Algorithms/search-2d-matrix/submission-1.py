class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n_rows = len(matrix)
        n_cols = len(matrix[0])
        nelem = n_rows*n_cols

        idx_l = 0
        idx_r = n_rows-1

        row_c = -1
        while idx_l <= idx_r:
            idx_m = (idx_l + idx_r) // 2
            if matrix[idx_m][0] <= target and matrix[idx_m][-1] >= target:
                row_c = idx_m
                break
            else:
                if matrix[idx_m][0] > target:
                    idx_r = idx_m - 1
                else:
                    idx_l = idx_m + 1
        if row_c == -1:
            return False

        idx_l = 0
        idx_r = n_cols-1
        while idx_l <= idx_r:
            idx_m = (idx_l + idx_r) // 2
            val_c = matrix[row_c][idx_m]
            if val_c == target:
                return True
            elif val_c > target:
                idx_r = idx_m - 1
            else:
                idx_l = idx_m + 1
        return False