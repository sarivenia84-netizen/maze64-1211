"""Fast stdlib-only solver for the 64-Maze Blitz bounty."""

import os


def shortest_path(grid, width, start, end):
    """Return the step count in a flat, wall-padded bytearray maze."""
    grid[start] = 35
    frontier = [start]
    steps = 0

    while frontier:
        steps += 1
        next_frontier = []
        append = next_frontier.append
        for cell in frontier:
            neighbor = cell - 1
            if grid[neighbor] != 35:
                if neighbor == end:
                    return steps
                grid[neighbor] = 35
                append(neighbor)

            neighbor = cell + 1
            if grid[neighbor] != 35:
                if neighbor == end:
                    return steps
                grid[neighbor] = 35
                append(neighbor)

            neighbor = cell - width
            if grid[neighbor] != 35:
                if neighbor == end:
                    return steps
                grid[neighbor] = 35
                append(neighbor)

            neighbor = cell + width
            if grid[neighbor] != 35:
                if neighbor == end:
                    return steps
                grid[neighbor] = 35
                append(neighbor)

        frontier = next_frontier

    return -1


def main():
    filename = os.listdir("/input")[0]
    with open("/input/" + filename, "rb") as source:
        data = source.read()

    position = 0

    def read_int():
        nonlocal position
        while data[position] <= 32:
            position += 1
        value = 0
        while data[position] > 32:
            value = value * 10 + data[position] - 48
            position += 1
        return value

    answers = []
    for _ in range(read_int()):
        rows = read_int()
        columns = read_int()
        width = columns + 2
        grid = bytearray(b"#") * ((rows + 2) * width)

        for row in range(1, rows + 1):
            while data[position] <= 32:
                position += 1
            offset = row * width + 1
            grid[offset:offset + columns] = data[position:position + columns]
            position += columns

        start = grid.find(83)
        end = grid.find(69)
        answers.append(str(shortest_path(grid, width, start, end)))

    output_name = filename[:-3] + ".out"
    with open("/output/" + output_name, "wb") as destination:
        destination.write(("\n".join(answers) + "\n").encode())


if __name__ == "__main__":
    main()
