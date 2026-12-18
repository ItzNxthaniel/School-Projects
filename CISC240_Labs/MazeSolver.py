allow_diags = False

def flood_fill(maze: list[list[str]], end_point: tuple[int, int], prev_spots: list[tuple[int, int]], next_points: list[tuple[int, int]], hops: int) -> tuple[list[tuple[int,int]], list[tuple[int, int]]]:
    global allow_diags
    new_next = []

    for from_point in next_points:
        points = [
            tuple(x + y for x, y in zip(from_point, (-1, 0))),      # North
            tuple(x + y for x, y in zip(from_point, (0, 1))),       # East
            tuple(x + y for x, y in zip(from_point, (1, 0))),       # South
            tuple(x + y for x, y in zip(from_point, (0, -1)))       # West
        ]

        if allow_diags:
            diag_points = [
                tuple(x + y for x, y in zip(from_point, (-1, 1))),  # North East
                tuple(x + y for x, y in zip(from_point, (1, 1))),   # South East
                tuple(x + y for x, y in zip(from_point, (-1, -1))), # North West
                tuple(x + y for x, y in zip(from_point, (1, -1)))   # South West
            ]
            points.extend(diag_points)

        for point in points:
            if point[0] < 0 or point[0] >= len(maze) or point[1] < 0 or point[1] >= len(maze[0]): continue
            if maze[point[0]][point[1]] != " ": continue
            if point in prev_spots: continue

            maze[point[0]][point[1]] = str(hops)
            new_next.append(point)

    if not new_next: return [], []

    prev_spots.extend(next_points)
    print_maze(maze)

    if end_point in new_next:
        return [], [end_point]

    return prev_spots, new_next

def find_shortest_path(maze: list[list[str]], start_point: tuple[int, int], end_point: tuple[int, int]) -> int | None:
    maze = maze.copy()
    if maze[start_point[0]][start_point[1]] == "X": return None
    if maze[end_point[0]][end_point[1]] == "X": return None
    if end_point == start_point: return 0

    maze[start_point[0]][start_point[1]] = "0"
    
    next_points = [start_point]
    changed_points = []
    hops = 0
    while len(next_points) > 0:
        hops += 1
        changed_points, next_points = flood_fill(maze, end_point, changed_points, next_points, hops)

        if not next_points: return None
        if end_point in next_points: return hops

    return None

def print_maze(maze: list[list[str]]) -> None:
    print()
    for row in maze:
        print(" ".join(row))

def main():
    global allow_diags

    args = input("Allow diagonal moves? (y/n): ").lower()
    if args == "y": allow_diags = True

    start_point = (0, 0)
    end_point = (2, 2)
    maze = [
        [" ", "X", " "],
        [" ", " ", "X"],
        ["X", " ", " "]
    ]

    print("Original Maze:")
    print_maze(maze)

    print()
    result = find_shortest_path(maze, start_point, end_point)
    if result is None:
        print("No solution found.")
        return

    print(f"{start_point} -> {end_point} takes, {result} hops.")

if __name__ == "__main__": main()
