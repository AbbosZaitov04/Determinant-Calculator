import numpy as np

def determinant_calculator(arr):
    m, n = arr.shape
    if m != n or m < 2:
        return None  

    if m == 2:
        return arr[0, 0] * arr[1, 1] - arr[0, 1] * arr[1, 0]

    determinant = 0

    for i in range(m):
        minor = np.delete(arr[1:], i, axis=1)
        sub_det = determinant_calculator(minor)
        if sub_det is None:
            return None
        determinant += (-1) ** i * arr[0, i] * sub_det

    return determinant


arr1 = np.array([[1, 2, 3],
                 [4, 5, 6],
                 [7, 8, 9]])

arr2 = np.array([[1, 2, 3, 4],
                 [5, 6, 0, 8],
                 [9, 10, 11, 12],
                 [13, 14, 15, 16]])

arr3 = np.array([[1, 2, 3, 4, 5],
                 [6, 7, 8, 9, 10],
                 [11, 12, 13, 14, 15],
                 [16, 17, 18, 19, 20],
                 [21, 22, 23, 24, 25]])

any_matrix = np.array([
    [3, 2, 5, 1, 4, 0, 6],
    [0, 1, 3, 2, 5, 7, 4],
    [6, 0, 2, 4, 1, 5, 3],
    [5, 3, 0, 7, 2, 1, 6],
    [1, 4, 6, 0, 3, 2, 5],
    [2, 7, 1, 5, 6, 4, 0],
    [4, 5, 7, 3, 0, 6, 2]
])

print(determinant_calculator(any_matrix))