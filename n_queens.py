import typing


def create_board(n: int) -> typing.List[typing.List[str]]:
    """Create an empty n x n chessboard."""
    return [["."] * n for _ in range(n)]


def is_safe(board: typing.List[typing.List[str]], row: int, col: int, n: int) -> bool:
    """Return True if it's safe to place a queen at board[row][col]."""
    # Check column for another queen.
    for i in range(row):
        if board[i][col] == "Q":
            return False

    # Check upper-left diagonal.
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == "Q":
            return False
        i -= 1
        j -= 1

    # Check upper-right diagonal.
    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i][j] == "Q":
            return False
        i -= 1
        j += 1

    return True


def solve_n_queens(n: int) -> typing.List[typing.List[typing.List[str]]]:
    """Return all valid n-queens boards using backtracking."""
    solutions: typing.List[typing.List[typing.List[str]]] = []
    board = create_board(n)

    def backtrack(row: int) -> None:
        if row == n:
            solutions.append([list(r) for r in board])
            return

        for col in range(n):
            if is_safe(board, row, col, n):
                board[row][col] = "Q"
                backtrack(row + 1)
                board[row][col] = "."

    backtrack(0)
    return solutions


def format_board(board: typing.List[typing.List[str]]) -> str:
    """Return a string representation of the board."""
    return "\n".join(" ".join(row) for row in board)


def main() -> None:
    try:
        n_input = input("Enter the value of N for the N-Queens problem: ").strip()
        n = int(n_input)
        if n < 1:
            raise ValueError("N must be at least 1.")
    except ValueError as error:
        print(f"Invalid input: {error}")
        return

    solutions = solve_n_queens(n)
    print(f"Found {len(solutions)} valid solution(s) for N = {n}.\n")

    for index, board in enumerate(solutions, start=1):
        print(f"Solution {index}:")
        print(format_board(board))
        print()


if __name__ == "__main__":
    main()
