class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Maybe we could implement binary search, but in multiple dimensinos?

        # Infact this could be faster than a flattened array, because we can check if targe is equal to/greater than/less than each of the adjacent indexes

        # What math can we do to find l+r//2, but with multiple dims

        # Maybe lm+rm //2 to get center row, the ln+rn//2 to get center column?

        top_row = left_col = 0
        bottom_row = len(matrix) - 1
        right_col = len(matrix[0]) - 1

        while top_row <= bottom_row:
            mid_row = (bottom_row + top_row) // 2
            if target < matrix[mid_row][0]:
                bottom_row = mid_row - 1
            elif target > matrix[mid_row][-1]:
                top_row = mid_row + 1
            else:
                # Found our row, check col
                top_row = bottom_row + 1
                while left_col <= right_col:
                    mid_col = (left_col + right_col) // 2
                    if target < matrix[mid_row][mid_col]:
                        right_col = mid_col - 1
                    elif target > matrix[mid_row][mid_col]:
                        left_col = mid_col + 1
                    else:
                        return True

        return False