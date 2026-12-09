def mat(a, b):
    """
    Multiplies two matrices a and b.

    Parameters:
    a (list of list of floats): The first matrix.
    b (list of list of floats): The second matrix.

    Returns:
    list of list of floats: The resulting matrix after multiplication.
    """
    # Get the number of rows and columns for both matrices
    rows_a = len(a)
    cols_a = len(a[0]) if rows_a > 0 else 0
    rows_b = len(b)
    cols_b = len(b[0]) if rows_b > 0 else 0

    # Check if multiplication is possible
    if cols_a != rows_b:
        raise ValueError("Number of columns in the first matrix must be equal to the number of rows in the second matrix.")

    # Initialize the result matrix with zeros
    result = [[0 for _ in range(cols_b)] for _ in range(rows_a)]

    # Perform matrix multiplication
    for i in range(rows_a):
        for j in range(cols_b):
            for k in range(cols_a):
                result[i][j] += a[i][k] * b[k][j]

    return result