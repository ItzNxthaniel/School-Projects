from dataclasses import dataclass

@dataclass
class Cell:
    row: int
    col: int

    def __eq__(self, other):
        return self.row == other.row and self.col == other.col

    def __add__(self, other):
        return Cell(self.row + other.row, self.col + other.col)

def carve_pattern(matrix: list[list[int]]) -> None:
    width_depth = len(matrix[0]) // 2
    height_depth = len(matrix) // 2
    middle = Cell(height_depth, width_depth)
    position = middle

    while width_depth > -1:
        left_position = position + Cell(0, -width_depth)
        right_position = position + Cell(0, width_depth)
        matrix[left_position.row][left_position.col] = "-"
        matrix[right_position.row][right_position.col] = "-"
        width_depth -= 1

    while height_depth > -1:
        top_position = position + Cell(-height_depth, 0)
        bottom_position = position + Cell(height_depth, 0)
        matrix[top_position.row][top_position.col] = "|"
        matrix[bottom_position.row][bottom_position.col] = "|"
        height_depth -= 1

    matrix[middle.row][middle.col] = "+"

def create_matrix(width: int, height: int) -> list[list[int]]:
    list_out: list[list[int]] = []
    num = 1

    for i in range(height):
        row: list[int] = []
        for j in range(width):
            row.append(num)
            num += 1
        list_out.append(row)

    return list_out

def print_matrix(matrix_in: list[list[int]]) -> None:
    print()
    for row in matrix_in:
        print(" ".join(map(str, row)))

def main():
    width  = int(input("Please enter a number for width: "))
    while width % 2 == 0:
        width = int(input("Please enter an odd number for width: "))

    height = int(input("Please enter a number for height: "))
    while height % 2 == 0:
        height = int(input("Please enter an odd number for height: "))

    print(f"Alright your shape will be {width}x{height}:")


    matrix = create_matrix(width, height)
    print_matrix(matrix)

    carve_pattern(matrix)
    print_matrix(matrix)

if __name__ == "__main__": main()