def print_board(board, n):
    """Utility function to print the board in a readable format."""
    for row in board:
        print(" ".join(["Q" if x == 1 else "." for x in row]))
    print("\n")

def is_safe(board, row, col, n):
    """
    Check if it's safe to place a queen at board[row][col].
    Note: Since we place queens column by column from left to right,
    we only need to check the left side for attacks.
    """
    # 1. Check this row on the left side
    for i in range(col):
        if board[row][i] == 1:
            return False

    # 2. Check upper diagonal on the left side
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False

    # 3. Check lower diagonal on the left side
    for i, j in zip(range(row, n, 1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False

    return True

def solve_n_queens_util(board, col, n):
    """The recursive backtracking function to solve the problem."""
    # Base case: If all queens are placed, return True
    if col >= n:
        return True

    # Consider this column and try placing this queen in all rows one by one
    for i in range(n):
        if is_safe(board, i, col, n):
            # Place the queen
            board[i][col] = 1

            # Recur to place the rest of the queens
            if solve_n_queens_util(board, col + 1, n):
                return True

            # If placing queen in board[i][col] doesn't lead to a solution,
            # then BACKTRACK: remove the queen (set to 0)
            board[i][col] = 0

    # If the queen cannot be placed in any row in this column, return False
    return False

def solve_n_queens():
    try:
        n = int(input("Enter the number of queens (e.g., 4, 8): "))
        if n <= 0:
            print("Please enter a positive integer.")
            return
        if n in [2, 3]:
            print(f"No solution exists for {n} queens.")
            return

        # Initialize the chessboard as a 2D array of 0s
        board = [[0 for _ in range(n)] for _ in range(n)]

        if not solve_n_queens_util(board, 0, n):
            print("Solution does not exist")
            return

        print(f"\nSolution for {n}-Queens:")
        print_board(board, n)

    except ValueError:
        print("Invalid input! Please enter a whole number.")

if __name__ == "__main__":
    solve_n_queens()