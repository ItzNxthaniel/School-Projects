from dataclasses import dataclass

@dataclass
class Cell:
    row: int
    col: int

    def __eq__(self, other):
        return self.row == other.row and self.col == other.col

    def __add__(self, other):
        return Cell(self.row + other.row, self.col + other.col)

def rotate(matrix: list[list[int]]):
    if len(matrix) < 2: return

    height = len(matrix)
    width = len(matrix[0])

    if width != height and height < 2: return

    directions = [
        Cell(1, 0),     # Down
        Cell(0, 1),     # Right
        Cell(-1, 0),    # Up
        Cell(0, -1)     # Left
    ]

    corners = [
        Cell(0, 0),
        Cell(0, width - 1),
        Cell(height - 1, width - 1),
        Cell(height - 1, 0)
    ]

    position = Cell(0, 0)
    first = matrix[0][0]
    direction_index = 0

    while direction_index < len(directions):
        next_cell = directions[direction_index]
        next_cell = position + next_cell
        matrix[position.row][position.col] = matrix[next_cell.row][next_cell.col]

        position = next_cell
        if position in corners:
            direction_index += 1

    matrix[0][1] = first

def rotate2(matrix: list[list[int]]):
    height = len(matrix)
    width = len(matrix[0])

    if width != height and height < 2: return

    first = matrix[0][0]
    for i in range(height - 1):
        matrix[i][0] = matrix[i + 1][0]

    for i in range(width - 1):
        matrix[height - 1][i] = matrix[height - 1][i + 1]

    for i in range(height - 1, -1, -1):
        matrix[i][width - 1] = matrix[i - 1][width - 1]

    for i in range(width - 1, 0, -1):
        matrix[0][i] = matrix[0][i - 1]

    matrix[0][1] = first

    print_matrix(matrix)

def print_matrix(matrix_in: list[list[int]]) -> None:
    print()
    print("\n".join([str(row) for row in matrix_in]))

def main():
    matrix: list[list[int]] = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    print_matrix(matrix)

    rotate(matrix)
    print_matrix(matrix)

if __name__ == "__main__": main()