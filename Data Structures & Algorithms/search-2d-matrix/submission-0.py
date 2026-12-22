class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = len(matrix)
        col = len(matrix[0])

        left = 0
        right = (row * col) - 1

        while left <= right:
            m = (left + right) // 2

            row = (m // len(matrix[0]))
            col = m % len(matrix[0])
            if  matrix[row][col] == target:
                return True
            elif matrix[row][col] > target:
                right = m - 1
            else:
                left = m + 1
        return False