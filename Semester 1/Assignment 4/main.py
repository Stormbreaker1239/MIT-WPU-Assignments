# 1272261005

# Python Assignment to make a menu driven matrix calculator that can perform addition, subtraction, multiplication, and transpose of matrices using numpy

import numpy as np

def matrix_construction(rows, cols, matrix_name):
    """Constructs a matrix of given dimensions with user input."""
    print(f"Enter the elements of the matrix {matrix_name} ({rows}x{cols}):")
    matrix = []
    for i in range(rows):
        row = list(map(float, input(f"Row {i + 1}: ").split()))
        if len(row) != cols:
            raise ValueError(f"Expected {cols} elements, got {len(row)}.")
        matrix.append(row)
    return np.array(matrix)

while True:
    a = int(input("What operation do you want to perform?\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Transpose\n5. Exit\nEnter your choice (1-5): "))
    if a == 5:
        print("Exiting the program.")
        break
    if a in [1, 2, 3]:
        rows1 = int(input("Enter the number of rows for the first matrix: "))
        cols1 = int(input("Enter the number of columns for the first matrix: "))
        matrix1 = matrix_construction(rows1, cols1, "A")

        rows2 = int(input("Enter the number of rows for the second matrix: "))
        cols2 = int(input("Enter the number of columns for the second matrix: "))
        matrix2 = matrix_construction(rows2, cols2, "B")

        if a == 1:
            if (rows1, cols1) != (rows2, cols2):
                print("Error: Matrices must have the same dimensions for addition.")
            else:
                result = matrix1 + matrix2
                print("Result of Addition:\n", result)
        elif a == 2:
            if (rows1, cols1) != (rows2, cols2):
                print("Error: Matrices must have the same dimensions for subtraction.")
            else:
                result = matrix1 - matrix2
                print("Result of Subtraction:\n", result)
        elif a == 3:
            if cols1 != rows2:
                print("Error: Number of columns in the first matrix must equal number of rows in the second matrix for multiplication.")
            else:
                result = np.dot(matrix1, matrix2)
                print("Result of Multiplication:\n", result)
    elif a == 4:
        rows = int(input("Enter the number of rows for the matrix: "))
        cols = int(input("Enter the number of columns for the matrix: "))
        matrix = matrix_construction(rows, cols, "A")
        result = np.transpose(matrix)
        print("Result of Transpose:\n", result)

