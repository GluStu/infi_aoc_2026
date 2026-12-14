
MOD = 94905947
SPIN_MOD = 23

UP, RIGHT, DOWN, LEFT = range(4)

MOVEMENT = [(-1, 0), (0, 1), (1, 0), (0, -1)] # up, right, down, left


def turn_left(d):
    return (d - 1) % 4


def turn_right(d):
    return (d + 1) % 4


def simulate(original, y, l, r):   # (y, l, r) -> (exit, count, energy)
    grid = [row.copy() for row in original]

    H = len(grid)
    W = len(grid[0])

    x = -1
    d = RIGHT

    while True:
        dy, dx = MOVEMENT[d]
        ny = y + dy
        nx = x + dx

        # top wall
        if ny < 0:
            d = turn_right(d)
            r = r % 23 + 1
            continue

        # bottom wall
        if ny >= H:
            d = turn_left(d)
            l = l % 23 + 1
            continue

        # left wall
        if nx < 0:
            if y < H // 2:
                d = turn_right(d)
                r = r % 23 + 1
            else:
                d = turn_left(d)
                l = l % 23 + 1
            continue

        # right exit
        if nx >= W:
            return y, l, r

        # enter next cell
        y, x = ny, nx
        cell = grid[y][x]

        if cell == ".":
            continue

        if cell == "/":
            if d == RIGHT:
                d = turn_left(d)
                l = l % 23 + 1
            elif d == UP:
                d = turn_right(d)
                r = r % 23 + 1
            elif d == LEFT:
                d = turn_left(d)
                l = l % 23 + 1
            elif d == DOWN:
                d = turn_right(d)
                r = r % 23 + 1

            grid[y][x] = "."

        elif cell == "\\":
            if d == RIGHT:
                d = turn_right(d)
                r = r % 23 + 1
            elif d == DOWN:
                d = turn_left(d)
                l = l % 23 + 1
            elif d == LEFT:
                d = turn_right(d)
                r = r % 23 + 1
            elif d == UP:
                d = turn_left(d)
                l = l % 23 + 1

            grid[y][x] = "."

        # spin
        elif cell == "+":
            if l < r:
                d = turn_left(d)
                l = l % 23 + 1
            elif l > r:
                d = turn_right(d)
                r = r % 23 + 1

            grid[y][x] = "."


def solve(original, n):
    y, l, r = 0, 1, 1
    e = 0

    seen = {}

    i = 0

    while i < n:
        state = (y, l, r)

        if state in seen:
            old_i, old_e = seen[state]

            cycle_length = i - old_i
            cycle_energy = (e - old_e) % MOD

            remaining = n - i
            cycles = remaining // cycle_length

            e = (e + cycles * cycle_energy) % MOD
            i += cycles * cycle_length

            if i == n:
                break

            seen.clear()

        else:
            seen[state] = (i, e)

        y, l, r = simulate(original, y, l, r)
        e = (e + l * r) % MOD
        i += 1

    return e


with open("input.txt", "r") as f:
    grid = [
        list(line.strip())
        for line in f
        if line.strip()
    ]

print("10: ", solve(grid, 10))

print("10^15: ", solve(grid, 10**15))
